#!/usr/bin/env python3
"""Statically extract only the headless core service and resources from a
Hillstone Secure Connect Qt Installer Framework (.run) binary.

Never executes the vendor installer or any extracted ELF binary.
Strips the Qt5 GUI executable, bundled Qt/ICU libraries, plugins, desktop
launcher, and vendor install scripts.
"""

from __future__ import annotations

import hashlib
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

QT_IFW_MAGIC_COOKIE = 0xC2630A1C99D668F8
CORE_BINARY_REL = "bin/HillstoneSecureConnectService"
GUI_BINARY_REL = "bin/HillstoneSecureConnect"
PRIVACY_RCC_PATH = "HillstoneSecureConnect/privacy.txt"


def parse_elf64_end(data: bytes) -> int:
    if len(data) < 64 or data[0:4] != b"\x7fELF":
        raise ValueError("Input is not a valid ELF binary")
    if data[4] != 2 or data[5] != 1:
        raise ValueError("Only 64-bit little-endian ELF binaries are supported")
    e_shoff, = struct.unpack_from("<Q", data, 40)
    e_shentsize, e_shnum = struct.unpack_from("<HH", data, 58)
    elf_end = e_shoff + e_shentsize * e_shnum
    if elf_end <= 0 or elf_end >= len(data):
        raise ValueError(f"Invalid ELF section end offset: {elf_end}")
    return elf_end


def parse_qt_ifw_overlay(data: bytes, elf_end: int) -> tuple[int, int, dict[str, tuple[int, int]]]:
    if len(data) < 80:
        raise ValueError("File is too small to contain a Qt IFW footer")
    (
        _index_off,
        _index_size,
        _reserved,
        rcc_size,
        _rcc_total,
        table_pad,
        _res_count,
        data_size,
        _marker,
        cookie,
    ) = struct.unpack_from("<10Q", data, len(data) - 80)

    if cookie != QT_IFW_MAGIC_COOKIE:
        raise ValueError(
            f"Unexpected Qt IFW magic cookie: 0x{cookie:016x} (expected 0x{QT_IFW_MAGIC_COOKIE:016x})"
        )

    overlay_base = len(data) - data_size
    if overlay_base != elf_end:
        raise ValueError(
            f"Overlay base mismatch: footer gives {overlay_base}, ELF ends at {elf_end}"
        )

    if data[overlay_base : overlay_base + 4] != b"qres":
        raise ValueError("Expected Qt RCC 'qres' header at overlay start")

    pos = overlay_base + rcc_size + table_pad
    _comp_count, arch_count = struct.unpack_from("<QQ", data, pos)
    pos += 16

    entries: dict[str, tuple[int, int]] = {}
    for _ in range(arch_count):
        (name_len,) = struct.unpack_from("<Q", data, pos)
        pos += 8
        name = data[pos : pos + name_len].decode("utf-8")
        pos += name_len
        rel_off, size = struct.unpack_from("<QQ", data, pos)
        pos += 16
        abs_off = overlay_base + rel_off
        if abs_off + size > len(data):
            raise ValueError(f"Archive entry '{name}' exceeds file bounds")
        entries[name] = (abs_off, size)

    return overlay_base, rcc_size, entries


def verify_and_dump_archive(data: bytes, entries: dict[str, tuple[int, int]], name: str, dest: Path) -> None:
    abs_off, size = entries[name]
    blob = data[abs_off : abs_off + size]
    sha_name = f"{name}.sha1"
    if sha_name in entries:
        s_off, s_size = entries[sha_name]
        expected = data[s_off : s_off + s_size].decode("ascii").strip().lower()
        actual = hashlib.sha1(blob).hexdigest().lower()
        if actual != expected:
            raise ValueError(f"SHA-1 mismatch for {name}: expected {expected}, got {actual}")
    dest.write_bytes(blob)


def extract_rcc_file(rcc: bytes, target_path: str) -> bytes | None:
    if rcc[0:4] != b"qres":
        return None
    version, tree_off, data_off, names_off = struct.unpack_from(">IIII", rcc, 4)
    node_size = 14 if version == 1 else 22

    def read_name(name_rel: int) -> str:
        p = names_off + name_rel
        (length,) = struct.unpack_from(">H", rcc, p)
        return rcc[p + 6 : p + 6 + length * 2].decode("utf-16-be")

    def walk(idx: int, prefix: str) -> bytes | None:
        p = tree_off + idx * node_size
        name_rel, flags = struct.unpack_from(">IH", rcc, p)
        name = read_name(name_rel) if idx != 0 else ""
        full = f"{prefix}/{name}".lstrip("/") if name else prefix
        if flags & 0x02:
            child_count, first_child = struct.unpack_from(">II", rcc, p + 6)
            for c in range(child_count):
                found = walk(first_child + c, full)
                if found is not None:
                    return found
            return None
        if full == target_path:
            _country, _lang, d_off = struct.unpack_from(">HHI", rcc, p + 6)
            dp = data_off + d_off
            (d_len,) = struct.unpack_from(">I", rcc, dp)
            raw = rcc[dp + 4 : dp + 4 + d_len]
            if flags & 0x01:
                (unc_len,) = struct.unpack_from(">I", raw, 0)
                content = zlib.decompress(raw[4:])
                if len(content) != unc_len:
                    raise ValueError(f"RCC decompression size mismatch for {full}")
                return content
            return raw
        return None

    return walk(0, "")


def find_archive(entries: dict[str, tuple[int, int]], suffix: str) -> str:
    matches = [name for name in entries if name.endswith(suffix)]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly 1 archive ending with '{suffix}', found: {matches}")
    return matches[0]


def main() -> int:
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <installer.run> <output-dir>", file=sys.stderr)
        return 2

    run_path = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    data = run_path.read_bytes()

    elf_end = parse_elf64_end(data)
    overlay_base, rcc_size, entries = parse_qt_ifw_overlay(data, elf_end)

    bin_archive_name = find_archive(entries, "bin.7z")
    res_archive_name = find_archive(entries, "resources.7z")

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="hillstone-extract-") as tmp:
        tmp_path = Path(tmp)
        bin_7z = tmp_path / "bin.7z"
        res_7z = tmp_path / "resources.7z"
        verify_and_dump_archive(data, entries, bin_archive_name, bin_7z)
        verify_and_dump_archive(data, entries, res_archive_name, res_7z)

        # Extract ONLY the core daemon binary; explicitly never extract GUI binary.
        subprocess.run(
            ["7z", "x", "-y", f"-o{out_dir}", str(bin_7z), CORE_BINARY_REL],
            check=True,
        )
        subprocess.run(
            ["7z", "x", "-y", f"-o{out_dir}", str(res_7z)],
            check=True,
        )

    core_bin = out_dir / CORE_BINARY_REL
    gui_bin = out_dir / GUI_BINARY_REL
    if not core_bin.is_file():
        raise FileNotFoundError(f"Core service binary missing after extraction: {core_bin}")
    if gui_bin.exists():
        raise RuntimeError(f"GUI binary must not be extracted: {gui_bin}")
    os.chmod(core_bin, 0o755)

    rcc = data[overlay_base : overlay_base + rcc_size]
    privacy_bytes = extract_rcc_file(rcc, PRIVACY_RCC_PATH)
    if privacy_bytes is None:
        raise FileNotFoundError(f"Could not find '{PRIVACY_RCC_PATH}' inside Qt RCC block")
    (out_dir / "LICENSE-Hillstone").write_bytes(privacy_bytes)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
