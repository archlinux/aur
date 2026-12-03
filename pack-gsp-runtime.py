#!/usr/bin/env python3
# SPDX-License-Identifier: 0BSD
"""Assemble nvdriver's runtime files from published R580 firmware components."""

import argparse
from pathlib import Path
import sys


def read_archive(root, prefix):
    data = bytearray()
    symbols = {}
    for entry in sorted((root / prefix).glob('*.bin')):
        image = entry.read_bytes()
        symbol = f'{prefix}_BINDATA_LABEL_{entry.stem}_data'
        symbols[symbol] = (len(data), len(image))
        data.extend(image)
    if not symbols:
        raise ValueError(f'No published firmware components found for {prefix}')
    return bytes(data), 0, len(data), symbols


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('driver', type=Path)
    parser.add_argument('embedded', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()

    sys.path.insert(0, str(args.driver / 'tools'))
    import extract_gsp_boot_ucode as firmware

    for chip in ("ga102", "ad102"):
        prefixes = firmware.CHIPS[chip]
        destination = args.output / chip / 'gsp'
        destination.mkdir(parents=True, exist_ok=True)
        for kind, prefix in prefixes.items():
            archive = read_archive(args.embedded, prefix)
            if kind == 'bootloader':
                symbol = f'{prefix}_BINDATA_LABEL_UCODE_'
                desc = firmware.read_bindata(*archive, symbol + 'DESC_PROD_data', True)
                image = firmware.read_bindata(*archive, symbol + 'IMAGE_PROD_data', True)
                payload = firmware.pack_riscv_bootloader(desc, image)
            else:
                payload = firmware.extract_hs_archive(*archive, prefix)
            (destination / f'{kind}-580.bin').write_bytes(payload)


if __name__ == '__main__':
    main()
