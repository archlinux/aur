#!/usr/bin/env python3
"""Add the Nerd Fonts glyphs of PATCHED to ORIGINAL and write the result over PATCHED.

font-patcher saves through fontforge, which cannot write the large GPOS lookups
of Iosevka Charon (all kerning is lost). So only the code points that ORIGINAL
does not have are taken from the patched file, plus its name table; every other
table stays upstream's.
"""
import sys

from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont


def main(original, patched):
    font, nerd = TTFont(original), TTFont(patched)
    have, glyf, hmtx = font.getBestCmap(), font["glyf"], font["hmtx"]
    nerd_glyphs = nerd.getGlyphSet()
    subtables = [t for t in font["cmap"].tables if t.isUnicode() and t.format in (4, 12)]
    added = {}
    for code, source in sorted(nerd.getBestCmap().items()):
        if code in have:
            continue
        if source not in added:
            added[source] = name = f"nf.{len(added)}"
            recording = DecomposingRecordingPen(nerd_glyphs)
            nerd_glyphs[source].draw(recording)
            pen = TTGlyphPen(None)
            recording.replay(pen)
            glyph = pen.glyph()
            glyf[name] = glyph
            glyph.recalcBounds(glyf)
            hmtx[name] = (nerd["hmtx"][source][0], getattr(glyph, "xMin", 0))
        for table in subtables:
            if table.format == 12 or code <= 0xFFFF:
                table.cmap[code] = added[source]
    if not added:
        sys.exit(f"graft_nerd: {patched} has no glyphs that {original} lacks")
    font.setGlyphOrder(glyf.glyphOrder)
    font["name"] = nerd["name"]
    font.save(patched)
    print(f"graft_nerd: {len(added)} glyphs added to {original.rsplit('/', 1)[-1]}")


if __name__ == "__main__":
    main(*sys.argv[1:])
