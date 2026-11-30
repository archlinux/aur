#!/usr/bin/env python3
"""Add extra nominal sizes to the Xcursor files of a theme.

Each extra size is downscaled (Lanczos) from the largest bitmap of the cursor,
with the hotspot scaled accordingly. Existing sizes are kept untouched, so the
theme only gains sizes. Symlinked cursor names are skipped.

Usage: xcursor-add-sizes.py SIZES THEME_DIR [THEME_DIR...]
       SIZES is a comma-separated list, e.g. 16,22,28
"""
import os
import struct
import sys

import numpy as np
from PIL import Image

XCURSOR_MAGIC = b"Xcur"
IMAGE_TYPE = 0xFFFD0002


def read_xcursor(path):
    """Return [(nominal, w, h, xhot, yhot, delay, argb_bytes)] in file order."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:4] != XCURSOR_MAGIC:
        raise ValueError("not an Xcursor file")
    _, _, ntoc = struct.unpack_from("<III", data, 4)
    images = []
    for i in range(ntoc):
        typ, _, pos = struct.unpack_from("<III", data, 16 + i * 12)
        if typ != IMAGE_TYPE:
            raise ValueError("unsupported chunk type (comment?)")
        _, _, nominal, _, w, h, xhot, yhot, delay = struct.unpack_from("<9I", data, pos)
        images.append((nominal, w, h, xhot, yhot, delay, data[pos + 36 : pos + 36 + w * h * 4]))
    return images


def write_xcursor(path, images):
    ntoc = len(images)
    out = bytearray(struct.pack("<4sIII", XCURSOR_MAGIC, 16, 0x10000, ntoc))
    pos = 16 + ntoc * 12
    chunks = []
    for nominal, w, h, xhot, yhot, delay, pixels in images:
        out += struct.pack("<III", IMAGE_TYPE, nominal, pos)
        chunk = struct.pack("<9I", 36, IMAGE_TYPE, nominal, 1, w, h, xhot, yhot, delay) + pixels
        chunks.append(chunk)
        pos += len(chunk)
    for chunk in chunks:
        out += chunk
    with open(path, "wb") as f:
        f.write(out)


def resize_frame(frame, size):
    nominal, w, h, xhot, yhot, delay, pixels = frame
    scale = size / nominal
    nw, nh = max(1, round(w * scale)), max(1, round(h * scale))
    bgra = np.frombuffer(pixels, np.uint8).reshape(h, w, 4).astype(np.float32)
    a = bgra[..., 3:4]
    # premultiplied BGRA -> straight RGBA (PIL premultiplies internally when resizing)
    rgb = np.where(a > 0, bgra[..., 2::-1] * 255 / np.maximum(a, 1), 0)
    rgba = np.concatenate([np.clip(rgb, 0, 255), a], axis=2).round().astype(np.uint8)
    img = Image.fromarray(rgba, "RGBA").resize((nw, nh), Image.LANCZOS)
    res = np.asarray(img).astype(np.float32)
    ra = res[..., 3:4]
    prem = np.clip(res[..., :3] * ra / 255, 0, 255)[..., ::-1]  # RGB -> BGR, premultiplied
    out = np.concatenate([prem, ra], axis=2).round().astype(np.uint8)
    hot = lambda v, n: min(n - 1, round(v * scale))
    return (size, nw, nh, hot(xhot, nw), hot(yhot, nh), delay, out.tobytes())


def process(path, sizes):
    images = read_xcursor(path)
    have = {im[0] for im in images}
    biggest = max(have)
    source = [im for im in images if im[0] == biggest]
    added = []
    for size in sizes:
        if size not in have:
            added += [resize_frame(fr, size) for fr in source]
    if not added:
        return 0
    merged = images + added
    merged.sort(key=lambda im: im[0])  # stable: keeps animation frame order
    write_xcursor(path, merged)
    return len(added)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    sizes = [int(s) for s in sys.argv[1].split(",") if s]
    for theme in sys.argv[2:]:
        src = os.path.join(theme.rstrip("/"), "cursors")
        done = 0
        for name in sorted(os.listdir(src)):
            path = os.path.join(src, name)
            if os.path.islink(path) or not os.path.isfile(path):
                continue
            try:
                process(path, sizes)
                done += 1
            except ValueError as e:
                print(f"  skip {name}: {e}", file=sys.stderr)
        print(f"{os.path.basename(theme.rstrip('/'))}: sizes {sizes} added to {done} cursors")


if __name__ == "__main__":
    main()
