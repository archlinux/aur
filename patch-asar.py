#!/usr/bin/env python3
"""Safely inject/remove the antigravity-translucent hook in Antigravity's app.asar.

Uses pure Python stdlib with exact Chromium Pickle header serialization and
SHA-256 block integrity recalculation so Electron integrity checks stay valid.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import struct
import sys
import tempfile
from pathlib import Path
from typing import Any

DEFAULT_ASAR = Path("/opt/Antigravity/resources/app.asar")
DEFAULT_RUNTIME = "/usr/lib/antigravity-translucent/runtime.cjs"
TARGET_REL = "dist/main.js"
BLOCK_SIZE = 4 * 1024 * 1024

MARKER_START = "/*__AGY_TRANSLUCENT_START__*/"
MARKER_END = "/*__AGY_TRANSLUCENT_END__*/"
MARKER_RE = re.compile(
    re.escape(MARKER_START) + r".*?" + re.escape(MARKER_END),
    re.DOTALL,
)


def make_snippet(runtime_path: str) -> str:
    js_path = json.dumps(runtime_path)
    return (
        f"{MARKER_START}"
        f"try{{require({js_path});}}catch(e){{console.error('[antigravity-translucent]',e);}}"
        f"{MARKER_END}"
    )


def compute_integrity(data: bytes) -> dict[str, Any]:
    full_hash = hashlib.sha256(data).hexdigest()
    blocks = [
        hashlib.sha256(data[i : i + BLOCK_SIZE]).hexdigest()
        for i in range(0, len(data), BLOCK_SIZE)
    ]
    if not blocks:
        blocks = [full_hash]
    return {
        "algorithm": "SHA256",
        "hash": full_hash,
        "blockSize": BLOCK_SIZE,
        "blocks": blocks,
    }


def read_asar(asar_path: Path) -> tuple[dict[str, Any], bytes]:
    with asar_path.open("rb") as f:
        prefix = f.read(16)
        if len(prefix) < 16:
            raise ValueError(f"Invalid ASAR file (too short): {asar_path}")
        p0, header_size, _header_obj_size, json_size = struct.unpack("<IIII", prefix)
        if p0 != 4:
            raise ValueError(f"Unexpected ASAR pickle prefix size: {p0}")
        json_bytes = f.read(json_size)
        if len(json_bytes) != json_size:
            raise ValueError("Truncated ASAR JSON header")
        header = json.loads(json_bytes.decode("utf-8"))
        base_offset = 8 + header_size
        f.seek(base_offset)
        payload = f.read()
    return header, payload


def write_asar_atomic(asar_path: Path, header: dict[str, Any], payload: bytes) -> None:
    json_bytes = json.dumps(header, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    json_size = len(json_bytes)
    pad = (4 - (json_size % 4)) % 4
    # Standard Chromium Pickle ASAR framing:
    # [0..4]: 4
    # [4..8]: object_pickle_len (= 4 + string_pickle_len)
    # [8..12]: string_pickle_len (= 4 + json_size + pad)
    # [12..16]: json_size
    # [16..16+json_size]: json_bytes
    # [16+json_size..16+json_size+pad]: zero pad
    # base_offset = 8 + object_pickle_len = 16 + json_size + pad
    string_pickle_len = 4 + json_size + pad
    object_pickle_len = 4 + string_pickle_len
    header_buf = (
        struct.pack("<IIII", 4, object_pickle_len, string_pickle_len, json_size)
        + json_bytes
        + (b"\x00" * pad)
    )

    fd, tmp_name = tempfile.mkstemp(prefix=f".{asar_path.name}.", suffix=".tmp", dir=str(asar_path.parent))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(header_buf)
            f.write(payload)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, asar_path)
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def get_node(header: dict[str, Any], rel_path: str) -> dict[str, Any]:
    node = header
    for part in rel_path.split("/"):
        node = node["files"][part]
    return node


def rebuild_payload_with_replacement(
    header: dict[str, Any],
    old_payload: bytes,
    target_rel: str,
    new_bytes: bytes,
) -> tuple[dict[str, Any], bytes]:
    new_payload_parts: list[bytes] = []
    cursor = 0

    def walk(node: dict[str, Any], prefix: str = "") -> None:
        nonlocal cursor
        files = node.get("files")
        if not isinstance(files, dict):
            return
        for name, entry in files.items():
            rel = f"{prefix}/{name}" if prefix else name
            if "files" in entry:
                walk(entry, rel)
                continue
            if entry.get("unpacked") or "link" in entry or "offset" not in entry:
                continue
            old_off = int(entry["offset"])
            old_size = int(entry["size"])
            if rel == target_rel:
                data = new_bytes
                entry["integrity"] = compute_integrity(data)
            else:
                data = old_payload[old_off : old_off + old_size]
            entry["offset"] = str(cursor)
            entry["size"] = len(data)
            new_payload_parts.append(data)
            cursor += len(data)

    walk(header)
    return header, b"".join(new_payload_parts)


def read_target_bytes(header: dict[str, Any], payload: bytes) -> bytes:
    node = get_node(header, TARGET_REL)
    off = int(node["offset"])
    size = int(node["size"])
    return payload[off : off + size]


def verify_entry_integrity(header: dict[str, Any], payload: bytes, rel_path: str) -> bool:
    node = get_node(header, rel_path)
    integ = node.get("integrity")
    if not isinstance(integ, dict):
        return True
    data = read_target_bytes(header, payload) if rel_path == TARGET_REL else payload[int(node["offset"]) : int(node["offset"]) + int(node["size"])]
    calc = compute_integrity(data)
    return calc["hash"] == integ.get("hash") and calc["blocks"] == integ.get("blocks")


def inject_snippet(source: str, snippet: str) -> str:
    stripped = MARKER_RE.sub("", source)
    strict_match = re.match(r'^(\s*(?:\/\/[^\n]*\n|\/\*.*?\*\/\s*)*["\']use strict["\'];?)', stripped, re.DOTALL)
    if strict_match:
        end = strict_match.end()
        return stripped[:end] + snippet + stripped[end:]
    return snippet + stripped


def strip_snippet(source: str) -> str:
    return MARKER_RE.sub("", source)


def cmd_status(asar_path: Path) -> int:
    if not asar_path.is_file():
        print(f"ASAR not found: {asar_path}", file=sys.stderr)
        return 1
    header, payload = read_asar(asar_path)
    main_text = read_target_bytes(header, payload).decode("utf-8")
    patched = MARKER_START in main_text and MARKER_END in main_text
    integ_ok = verify_entry_integrity(header, payload, TARGET_REL)
    print(f"asar:      {asar_path}")
    print(f"patched:   {'yes' if patched else 'no'}")
    print(f"integrity: {'ok' if integ_ok else 'MISMATCH'}")
    return 0 if integ_ok else 2


def cmd_apply(asar_path: Path, runtime_path: str) -> int:
    if not asar_path.is_file():
        print(f"[antigravity-translucent] ASAR not found: {asar_path}", file=sys.stderr)
        return 1
    header, payload = read_asar(asar_path)
    main_bytes = read_target_bytes(header, payload)
    main_text = main_bytes.decode("utf-8")
    snippet = make_snippet(runtime_path)
    new_text = inject_snippet(main_text, snippet)
    if new_text == main_text:
        if verify_entry_integrity(header, payload, TARGET_REL):
            print(f"[antigravity-translucent] already patched: {asar_path}")
            return 0
    new_bytes = new_text.encode("utf-8")
    header, new_payload = rebuild_payload_with_replacement(header, payload, TARGET_REL, new_bytes)
    write_asar_atomic(asar_path, header, new_payload)
    print(f"[antigravity-translucent] patched {asar_path}")
    return 0


def cmd_restore(asar_path: Path) -> int:
    if not asar_path.is_file():
        print(f"[antigravity-translucent] ASAR not found: {asar_path}", file=sys.stderr)
        return 1
    header, payload = read_asar(asar_path)
    main_bytes = read_target_bytes(header, payload)
    main_text = main_bytes.decode("utf-8")
    if MARKER_START not in main_text:
        print(f"[antigravity-translucent] not patched: {asar_path}")
        return 0
    new_text = strip_snippet(main_text)
    new_bytes = new_text.encode("utf-8")
    header, new_payload = rebuild_payload_with_replacement(header, payload, TARGET_REL, new_bytes)
    write_asar_atomic(asar_path, header, new_payload)
    print(f"[antigravity-translucent] restored {asar_path}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Patch or restore Antigravity app.asar for translucency.")
    parser.add_argument("action", choices=["apply", "restore", "status"])
    parser.add_argument("--asar", type=Path, default=DEFAULT_ASAR)
    parser.add_argument("--runtime", default=DEFAULT_RUNTIME)
    args = parser.parse_args()

    if args.action == "status":
        return cmd_status(args.asar)
    if args.action == "apply":
        return cmd_apply(args.asar, args.runtime)
    return cmd_restore(args.asar)


if __name__ == "__main__":
    raise SystemExit(main())
