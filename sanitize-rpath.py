#!/usr/bin/env python3
"""Sanitize ELF RPATH/RUNPATH entries in an unpacked iVMS-4200 install tree.

Drops build-machine absolute paths, nonexistent build directories, and
insecure CWD-relative paths while normalizing './' and '$ORIGIN/lib' to
the appropriate '$ORIGIN'-relative bundled library root.
"""

import argparse
import os
import subprocess
import sys

ELF_MAGIC = b"\x7fELF"
DROP_PREFIXES = ("/home/", "/opt/Qt", "/data/")
DROP_EXACT = {"./engines", "./openssl", "./openssl/engines"}
LIB_ROOTS = (
    "iVMS-4200Client/Client/Player",
    "iVMS-4200Client/Server",
    "iVMS-4200Client/Client",
)


def is_elf(path: str) -> bool:
    with open(path, "rb") as f:
        return f.read(4) == ELF_MAGIC


def read_elf_rpaths(path: str) -> tuple[str | None, str | None]:
    dyn = subprocess.check_output(
        ["readelf", "-d", path], text=True, stderr=subprocess.DEVNULL
    )
    rpath: str | None = None
    runpath: str | None = None
    for line in dyn.splitlines():
        if "(RPATH)" in line:
            rpath = line.split("[", 1)[1].rsplit("]", 1)[0]
        elif "(RUNPATH)" in line:
            runpath = line.split("[", 1)[1].rsplit("]", 1)[0]
    return rpath, runpath


def resolve_origin_root(rel_dir: str) -> str:
    lib_root = LIB_ROOTS[-1]
    for candidate in LIB_ROOTS:
        if rel_dir == candidate or rel_dir.startswith(candidate + "/"):
            lib_root = candidate
            break
    rel_to_root = os.path.relpath(lib_root, rel_dir)
    return "$ORIGIN" if rel_to_root == "." else f"$ORIGIN/{rel_to_root}"


def sanitize_entries(orig: str, origin_root: str) -> str:
    cleaned: list[str] = []
    for entry in (t for t in orig.split(":") if t):
        if (
            entry in DROP_EXACT
            or entry.startswith(DROP_PREFIXES)
            or entry.endswith("/lib_run")
        ):
            continue
        if entry == "./":
            entry = origin_root
        elif entry == "$ORIGIN/lib":
            entry = "$ORIGIN"
        elif not entry.startswith("$ORIGIN") and not entry.startswith("/"):
            continue
        entry = entry.rstrip("/") or "/"
        if entry not in cleaned:
            cleaned.append(entry)
    return ":".join(cleaned)


def sanitize_tree(
    root: str, *, dry_run: bool = False, verbose: bool = False
) -> tuple[int, int]:
    if not os.path.isdir(root):
        raise ValueError(f"target directory does not exist: {root!r}")

    updated = 0
    removed = 0
    for dirpath, _, filenames in os.walk(root):
        for fn in sorted(filenames):
            path = os.path.join(dirpath, fn)
            if os.path.islink(path) or not is_elf(path):
                continue

            rpath, runpath = read_elf_rpaths(path)
            if rpath is None and runpath is None:
                continue

            rel_dir = os.path.relpath(dirpath, root)
            origin_root = resolve_origin_root(rel_dir)
            orig = runpath if runpath is not None else rpath
            assert orig is not None
            new_val = sanitize_entries(orig, origin_root)

            if rpath is None and new_val == runpath:
                continue

            rel_path = os.path.relpath(path, root)
            if new_val:
                if verbose:
                    print(f"set    {rel_path}: {orig!r} -> {new_val!r}")
                if not dry_run:
                    subprocess.run(
                        ["patchelf", "--set-rpath", new_val, path], check=True
                    )
                updated += 1
            else:
                if verbose:
                    print(f"remove {rel_path}: {orig!r}")
                if not dry_run:
                    subprocess.run(["patchelf", "--remove-rpath", path], check=True)
                removed += 1

    return updated, removed


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sanitize ELF RPATH/RUNPATH entries in an unpacked iVMS-4200 tree."
    )
    parser.add_argument(
        "root_dir", help="Install root directory (containing iVMS-4200Client/)"
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="Report changes without modifying files"
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Print each modified ELF file"
    )
    args = parser.parse_args()

    updated, removed = sanitize_tree(
        args.root_dir, dry_run=args.dry_run, verbose=args.verbose
    )
    prefix = "Would sanitize" if args.dry_run else "Sanitized"
    print(f"{prefix} ELF RPATH/RUNPATH (updated {updated}, removed {removed})")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"sanitize-rpath error: {exc}", file=sys.stderr)
        sys.exit(1)
