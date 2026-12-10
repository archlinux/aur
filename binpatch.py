#!/usr/bin/env python3
"""Minimal, strict, human-readable binary patcher for .binpatch files.

Patch format:
    # Full-line comments start with '#' or ';'
    --- relative/path/to/binary
    @ 0x12345  ; optional comment (symbol / VA)
    - aa bb cc ; original assembly / source note
    + dd ee ff ; replacement assembly / source note

Multiple '-' or '+' lines within one '@' hunk are concatenated in order.
All hunks in a patch file are verified before any bytes are written.
"""

import argparse
import os
import stat
import sys
import tempfile
from dataclasses import dataclass


@dataclass
class Hunk:
    patch_file: str
    line_no: int
    rel_path: str
    offset: int
    old_bytes: bytes
    new_bytes: bytes


def _strip_comment(line: str) -> str:
    for sep in (";", "#"):
        idx = line.find(sep)
        if idx != -1:
            line = line[:idx]
    return line.strip()


def parse_binpatch(patch_path: str) -> list[Hunk]:
    hunks: list[Hunk] = []
    current_rel: str | None = None
    current_offset: int | None = None
    current_line: int = 0
    old_parts: list[bytes] = []
    new_parts: list[bytes] = []

    def flush() -> None:
        nonlocal current_offset, old_parts, new_parts
        if current_offset is None:
            return
        if current_rel is None:
            raise ValueError(
                f"{patch_path}:{current_line}: hunk at 0x{current_offset:x} has no target path"
            )
        old_data = b"".join(old_parts)
        new_data = b"".join(new_parts)
        if not old_data or not new_data:
            raise ValueError(
                f"{patch_path}:{current_line}: hunk at 0x{current_offset:x} "
                f"is missing '-' or '+' bytes"
            )
        if len(old_data) != len(new_data):
            raise ValueError(
                f"{patch_path}:{current_line}: length mismatch at {current_rel}+0x{current_offset:x}: "
                f"old={len(old_data)} bytes, new={len(new_data)} bytes"
            )
        hunks.append(
            Hunk(
                patch_file=patch_path,
                line_no=current_line,
                rel_path=current_rel,
                offset=current_offset,
                old_bytes=old_data,
                new_bytes=new_data,
            )
        )
        current_offset = None
        old_parts = []
        new_parts = []

    with open(patch_path, "r", encoding="utf-8") as f:
        for line_no, raw in enumerate(f, start=1):
            stripped = raw.strip()
            if not stripped or stripped.startswith(("#", ";")):
                continue
            if stripped.startswith("---"):
                flush()
                rel = _strip_comment(stripped[3:])
                if not rel:
                    raise ValueError(
                        f"{patch_path}:{line_no}: empty target path after '---'"
                    )
                current_rel = rel
                continue
            if stripped.startswith("@"):
                flush()
                if current_rel is None:
                    raise ValueError(
                        f"{patch_path}:{line_no}: '@' hunk before '--- <file>'"
                    )
                off_str = _strip_comment(stripped[1:])
                try:
                    current_offset = int(off_str, 0)
                except ValueError as e:
                    raise ValueError(
                        f"{patch_path}:{line_no}: invalid offset {off_str!r}"
                    ) from e
                if current_offset < 0:
                    raise ValueError(
                        f"{patch_path}:{line_no}: negative offset {off_str!r}"
                    )
                current_line = line_no
                continue
            if stripped.startswith(("-", "+")):
                if current_offset is None:
                    raise ValueError(
                        f"{patch_path}:{line_no}: '{stripped[0]}' line outside '@' hunk"
                    )
                hex_str = _strip_comment(stripped[1:])
                try:
                    data = bytes.fromhex(hex_str)
                except ValueError as e:
                    raise ValueError(
                        f"{patch_path}:{line_no}: invalid hex bytes {hex_str!r}"
                    ) from e
                if stripped.startswith("-"):
                    old_parts.append(data)
                else:
                    new_parts.append(data)
                continue
            raise ValueError(
                f"{patch_path}:{line_no}: unrecognized syntax: {raw.rstrip()!r}"
            )

    flush()
    if not hunks:
        raise ValueError(f"{patch_path}: no hunks found")
    return hunks


def _resolve_target(base_dir: str, h: Hunk) -> str:
    if os.path.isabs(h.rel_path):
        raise ValueError(
            f"{h.patch_file}:{h.line_no}: target path must be relative: {h.rel_path!r}"
        )
    base_real = os.path.realpath(base_dir)
    joined = os.path.normpath(os.path.join(base_real, h.rel_path))
    if os.path.commonpath([base_real, joined]) != base_real or joined == base_real:
        raise ValueError(
            f"{h.patch_file}:{h.line_no}: target path escapes base_dir: {h.rel_path!r}"
        )
    rel_norm = os.path.relpath(joined, base_real)
    cur = base_real
    for part in rel_norm.split(os.sep):
        cur = os.path.join(cur, part)
        if os.path.islink(cur):
            raise ValueError(
                f"{h.patch_file}:{h.line_no}: refusing to patch through symlink: {h.rel_path!r}"
            )
    return joined


def apply_patch(
    base_dir: str, patch_path: str, *, reverse: bool = False, check_only: bool = False
) -> int:
    hunks = parse_binpatch(patch_path)

    # Pass 1: resolve targets, reject overlapping hunks, and verify all hunks before mutating any file
    resolved_targets: list[tuple[Hunk, str]] = []
    intervals_by_target: dict[str, list[tuple[int, int, Hunk]]] = {}
    for h in hunks:
        target = _resolve_target(base_dir, h)
        start = h.offset
        end = h.offset + len(h.old_bytes)
        seen = intervals_by_target.setdefault(target, [])
        for prev_start, prev_end, prev_h in seen:
            if start < prev_end and prev_start < end:
                raise ValueError(
                    f"{h.patch_file}:{h.line_no}: hunk at {h.rel_path}+0x{start:x}..0x{end:x} "
                    f"overlaps with hunk at line {prev_h.line_no} (0x{prev_start:x}..0x{prev_end:x})"
                )
        seen.append((start, end, h))
        resolved_targets.append((h, target))

    for h, target in resolved_targets:
        expected = h.new_bytes if reverse else h.old_bytes
        with open(target, "rb") as f:
            f.seek(h.offset)
            actual = f.read(len(expected))
        if actual != expected:
            raise RuntimeError(
                f"{h.patch_file}:{h.line_no}: mismatch at {h.rel_path}+0x{h.offset:x}: "
                f"got {actual.hex(' ')}, expected {expected.hex(' ')}"
            )

    if check_only:
        return len(hunks)

    # Pass 2: apply all hunks per target via temp file + atomic os.replace()
    hunks_by_target: dict[str, list[Hunk]] = {}
    for h, target in resolved_targets:
        hunks_by_target.setdefault(target, []).append(h)

    for target, target_hunks in hunks_by_target.items():
        st = os.stat(target)
        with open(target, "rb") as f:
            data = bytearray(f.read())
        for h in target_hunks:
            replacement = h.old_bytes if reverse else h.new_bytes
            data[h.offset : h.offset + len(replacement)] = replacement

        target_dir = os.path.dirname(target)
        tmp_path: str | None = None
        try:
            with tempfile.NamedTemporaryFile(
                dir=target_dir,
                prefix=f".{os.path.basename(target)}.",
                suffix=".tmp",
                delete=False,
            ) as tmp:
                tmp_path = tmp.name
                tmp.write(data)
                tmp.flush()
                os.fsync(tmp.fileno())
            os.chmod(tmp_path, stat.S_IMODE(st.st_mode))
            os.replace(tmp_path, target)
            tmp_path = None
        finally:
            if tmp_path is not None:
                try:
                    os.unlink(tmp_path)
                except OSError:
                    pass

    return len(hunks)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Apply .binpatch files with strict byte verification."
    )
    parser.add_argument("base_dir", help="Root directory containing target binaries")
    parser.add_argument("patches", nargs="+", help=".binpatch file(s) to apply")
    parser.add_argument(
        "-R", "--reverse", action="store_true", help="Reverse-apply patch(es)"
    )
    parser.add_argument(
        "--check", action="store_true", help="Verify only without modifying files"
    )
    args = parser.parse_args()

    for patch_path in args.patches:
        count = apply_patch(
            args.base_dir, patch_path, reverse=args.reverse, check_only=args.check
        )
        action = (
            "Verified" if args.check else ("Reversed" if args.reverse else "Applied")
        )
        print(f"{action} {os.path.basename(patch_path)} ({count} hunk(s))")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"binpatch error: {exc}", file=sys.stderr)
        sys.exit(1)
