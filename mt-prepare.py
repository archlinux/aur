#!/usr/bin/env python3
"""Convert a Mission: THUNDERBOLT folder whose resource forks were saved as
`<name>.rsrc` AppleDouble sidecars into the `%<name>` layout Executor reads.

Usage: mt-prepare SRC_DIR DEST_DIR [ICON_DIR]

With ICON_DIR (e.g. ~/.local/share/icons/hicolor), the game's own
application icon is extracted from its resources and installed there.

Files already present in DEST_DIR are never overwritten, so saved games,
preferences and the scoreboard survive a re-run.
"""
import os
import shutil
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import macres  # noqa: E402

APPLEDOUBLE_MAGIC = 0x00051607
CREATOR = b"DDtb"
# Files whose Finder type was lost because they had no sidecar.
KNOWN_TYPES = {"Preferences": b"Dprf", "Scoreboard": b"Dscb", "Help": b"Dhlp"}


def is_appledouble(path):
    with open(path, "rb") as f:
        head = f.read(4)
    return len(head) == 4 and struct.unpack(">I", head)[0] == APPLEDOUBLE_MAGIC


def synth_appledouble(ftype, creator):
    """AppleDouble v2 header holding only a Finder-info entry."""
    finfo = ftype + creator + b"\0" * 24
    header = struct.pack(">II16sH", APPLEDOUBLE_MAGIC, 0x00020000, b"\0" * 16, 1)
    entry = struct.pack(">III", 9, len(header) + 12, len(finfo))
    return header + entry + finfo


def copy_new(src, dst):
    if not os.path.exists(dst):
        shutil.copy2(src, dst)


def write_new(dst, data):
    if not os.path.exists(dst):
        with open(dst, "wb") as f:
            f.write(data)


def convert(src_dir, dst_dir):
    for root, dirs, files in os.walk(src_dir):
        rel = os.path.relpath(root, src_dir)
        out = os.path.normpath(os.path.join(dst_dir, rel))
        os.makedirs(out, exist_ok=True)
        names = set(files)
        for name in files:
            src = os.path.join(root, name)
            if name.endswith(".rsrc") and is_appledouble(src):
                base = name[: -len(".rsrc")]
                copy_new(src, os.path.join(out, "%" + base))
                if base not in names:
                    # resource-only file (the application, fonts, graphics):
                    # Executor needs an (empty) data fork to exist.
                    write_new(os.path.join(out, base), b"")
                continue
            copy_new(src, os.path.join(out, name))
            if name + ".rsrc" not in names and name in KNOWN_TYPES:
                write_new(os.path.join(out, "%" + name),
                          synth_appledouble(KNOWN_TYPES[name], CREATOR))


APP_RSRC = "Mission THUNDERBOLT.rsrc"
APP_ICON_ID = 128


def install_icons(src_dir, icon_dir, name="mission-thunderbolt"):
    res = macres.resources(macres.appledouble(os.path.join(src_dir, APP_RSRC))[2])
    base = macres.icon_rgba(res[("icl8", APP_ICON_ID)], res[("ICN#", APP_ICON_ID)])
    for f in (1, 2, 4, 8):
        size = 32 * f
        out = os.path.join(icon_dir, f"{size}x{size}", "apps")
        os.makedirs(out, exist_ok=True)
        macres.write_png(os.path.join(out, name + ".png"), size, size,
                         macres.scale_nearest(base, 32, 32, f))


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    convert(sys.argv[1], sys.argv[2])
    if len(sys.argv) == 4:
        install_icons(sys.argv[1], sys.argv[3])
