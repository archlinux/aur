#!/usr/bin/env python3

"""Extract emoji PNGs from NotoColorEmoji CBDT font."""

import argparse
import re
import sys
import unicodedata
from itertools import chain
from pathlib import Path

from fontTools.ttLib import TTFont

SEQUENCES = {
    (0x1FAF5, 0x1F3FB): "emoji-index-pointing-at-the-viewer-light-skin-tone.png",
}
SKIP_RANGES = (
    (0x0000, 0x00A8),  # ASCII and Latin-1 punctuation/keycap bases (#, *, digits)
    (0x1F3FB, 0x1F3FF),  # skin tone modifiers (not standalone icons)
    (0x1F1E6, 0x1F1FF),  # regional indicators (flags)
    (0xE0020, 0xE007F),  # tags
    (0x20E3, 0x20E3),  # combining enclosing keycap
)


def skip(cp: int) -> bool:
    return any(lo <= cp <= hi for lo, hi in SKIP_RANGES)


def slug(cp: int) -> str:
    try:
        name = unicodedata.name(chr(cp))
    except ValueError:
        return f"u{cp:x}"
    name = name.lower().replace("&", " and ")
    return re.sub(r"[^a-z0-9]+", "-", name).strip("-") or f"u{cp:x}"


def image_data(strike: dict, glyph: str | None) -> bytes | None:
    return getattr(strike.get(glyph), "imageData", None)


def ligature_image(font: TTFont, strike: dict, glyphs: list[str]) -> bytes | None:
    base, *rest = glyphs
    lookups = (l for l in font["GSUB"].table.LookupList.Lookup if l.LookupType == 4)
    subs = chain.from_iterable(l.SubTable for l in lookups)
    ligs = chain.from_iterable(s.ligatures.get(base, []) for s in subs)
    for lig in ligs:
        if lig.Component == rest and (image := image_data(strike, lig.LigGlyph)):
            return image
    return None


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument(
        "font",
        nargs="?",
        type=Path,
        default=Path("/usr/share/fonts/noto/NotoColorEmoji.ttf"),
    )
    p.add_argument(
        "out", nargs="?", type=Path, default=Path(__file__).parent / "scalable/emotes"
    )
    return p.parse_args()


def main() -> int:
    args = parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    font = TTFont(args.font)
    strike = font["CBDT"].strikeData[0]
    cmap = font.getBestCmap()

    names: set[str] = set()
    for cp, glyph_name in sorted(cmap.items()):
        if skip(cp) or unicodedata.category(chr(cp))[0] in "CZM":
            continue
        if not (image := image_data(strike, glyph_name)):
            continue
        name = f"emoji-{slug(cp)}.png"
        if name in names:
            name = f"emoji-{slug(cp)}-u{cp:x}.png"
        names.add(name)
        (args.out / name).write_bytes(image)

    for seq, name in SEQUENCES.items():
        glyphs = [cmap.get(cp) for cp in seq]
        if not all(glyphs):
            continue
        if image := ligature_image(font, strike, glyphs):
            (args.out / name).write_bytes(image)
            names.add(name)
            print(f"added sequence {name}", file=sys.stderr)
        else:
            print(
                f"warning: sequence {''.join(map(chr, seq))} not found", file=sys.stderr
            )

    print(f"written {len(names)} icons to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
