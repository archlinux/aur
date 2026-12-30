#!/usr/bin/env python3
"""Read identity metadata out of the Apple font files themselves.

Everything here reads the OpenType `name` table rather than trusting filenames,
because Apple re-spins the DMGs without warning and has already changed both the
installer layout and the file naming between releases. The name table is the one
thing that has stayed stable across every re-spin we have seen.

Subcommands
-----------
version FILE...
    Print the highest font version found, normalised to a pacman-safe dotted
    number (``Version 22.0d5e4`` -> ``22.0.5.4``). Apple's scheme is
    ``<major>.<minor>d<dev>e<edit>``; each component is compared numerically so
    22.0d5e4 > 22.0d5e3 > 18.0d1e1, which keeps pkgver monotonic across re-spins.

families FILE...
    Print ``<file>\t<typographic family>`` for each font, e.g.
    ``SF-Pro-Text-Bold.otf<TAB>SF Pro Text``. Used to select subfamilies by what
    the font says it is rather than by filename pattern.

restore-layout SOURCE PATCHED
    Give PATCHED (font-patcher's output) the layout of SOURCE, the font it was
    made from. FontForge rewrites it: class kerning that does not fit its
    subtables is lost, cvNN labels are dropped, a GDEF that classes no mark is
    added and (in monospace mode) zero-width marks get a cell of their own.
    SOURCE's glyphs go back to their own glyph IDs, the added icons after them,
    and SOURCE's GSUB, GPOS, GDEF and kern are then copied byte for byte.

restore-trak SOURCE PATCHED
    Give PATCHED (font-patcher's output) the AAT ``trak`` table of SOURCE, the
    font it was made from. FontForge drops the table and renumbers the font's
    own name records, so the track names are copied under free name IDs.
"""

import argparse
import os
import re
import sys

try:
    from fontTools.ttLib import TTFont
    from fontTools.ttLib.reorderGlyphs import reorderGlyphs
    from fontTools.ttLib.tables.DefaultTable import DefaultTable
except ImportError:
    sys.exit("font_meta.py: python-fonttools is required")

# Apple's version strings look like "Version 22.0d5e4" or occasionally
# "Version 1.00". Capture the numeric parts in order; anything we cannot parse
# is skipped rather than allowed to corrupt pkgver.
_VER_RE = re.compile(
    r"(?:Version\s+)?(\d+)\.(\d+)(?:d(\d+))?(?:e(\d+))?", re.IGNORECASE
)


def _names(path):
    """Return {nameID: value} for the Windows platform, falling back to Mac."""
    font = TTFont(path, lazy=True, fontNumber=0)
    try:
        out = {}
        # Prefer platformID 3 (Windows/Unicode); fall back to whatever exists so
        # a font with only Macintosh names still yields usable metadata.
        for want_platform in (3, None):
            for rec in font["name"].names:
                if want_platform is not None and rec.platformID != want_platform:
                    continue
                if rec.nameID in out:
                    continue
                try:
                    out[rec.nameID] = str(rec)
                except Exception:
                    continue
            if out:
                break
        return out
    finally:
        font.close()


def _parse_version(text):
    """Turn an Apple version string into a comparable tuple, or None."""
    if not text:
        return None
    m = _VER_RE.search(text)
    if not m:
        return None
    return tuple(int(g) if g is not None else 0 for g in m.groups())


def cmd_version(paths):
    best = None
    for path in paths:
        try:
            names = _names(path)
        except Exception:
            # A single unreadable font must not sink the whole build; the caller
            # fails only if *nothing* was parseable.
            continue
        # nameID 5 is the version string; nameID 3 (unique ID) carries it too and
        # serves as a fallback when 5 is missing or unparseable.
        parsed = _parse_version(names.get(5)) or _parse_version(names.get(3))
        if parsed and (best is None or parsed > best):
            best = parsed
    if best is None:
        return 1
    # Trailing zero components carry no information; drop them so a plain
    # "Version 1.00" becomes "1.0" instead of "1.0.0.0".
    parts = list(best)
    while len(parts) > 2 and parts[-1] == 0:
        parts.pop()
    print(".".join(str(p) for p in parts))
    return 0


def cmd_families(paths):
    ok = False
    for path in paths:
        try:
            names = _names(path)
        except Exception:
            continue
        # nameID 16 is the typographic family ("SF Pro Text"); nameID 1 is the
        # legacy family, which for these fonts collapses weights into the family
        # ("SF Pro Text" too, but not guaranteed). Prefer 16, fall back to 1.
        family = names.get(16) or names.get(1)
        if not family:
            continue
        print("{}\t{}".format(os.path.basename(path), family.strip()))
        ok = True
    return 0 if ok else 1


_LAYOUT_TABLES = ("GDEF", "GPOS", "GSUB", "kern")


def _source_order(source, patched, path):
    """PATCHED's glyph order with SOURCE's glyphs first, at SOURCE's glyph IDs."""
    present = set(patched.getGlyphOrder())
    cmap, new_cmap = source.getBestCmap(), patched.getBestCmap()
    codes = {}
    for code, glyph in cmap.items():
        codes.setdefault(glyph, []).append(code)
    head = []
    for glyph in source.getGlyphOrder():
        if glyph not in present:  # an icon took its place under another name
            found = [new_cmap[c] for c in codes.get(glyph, ()) if c in new_cmap]
            if not found:
                sys.exit("font_meta.py: {}: glyph {} of the source is gone".format(
                    path, glyph))
            glyph = found[0]
        head.append(glyph)
    taken = set(head)
    if len(taken) != len(head):
        sys.exit("font_meta.py: {}: two source glyphs became one".format(path))
    return head + [g for g in patched.getGlyphOrder() if g not in taken]


def _layout_name_ids(source):
    """The name IDs the source's feature parameters point at."""
    ids = set()
    for tag in ("GSUB", "GPOS"):
        if tag not in source or not source[tag].table.FeatureList:
            continue
        for record in source[tag].table.FeatureList.FeatureRecord:
            params = record.Feature.FeatureParams
            if not params:
                continue
            for key, value in vars(params).items():
                if key.endswith("NameID") and value >= 256:
                    count = (params.NumNamedParameters
                             if key == "FirstParamUILabelNameID" else 1)
                    ids.update(range(value, value + count))
    return ids


def cmd_restore_layout(paths):
    if len(paths) != 2:
        sys.exit("font_meta.py: restore-layout takes SOURCE and PATCHED")
    source, patched = TTFont(paths[0]), TTFont(paths[1])
    upm, new_upm = source["head"].unitsPerEm, patched["head"].unitsPerEm
    if upm != new_upm:  # positions are in font units
        sys.exit("font_meta.py: {}: unitsPerEm {} is not the source's {}".format(
            paths[1], new_upm, upm))
    order = _source_order(source, patched, paths[1])
    for tag in _LAYOUT_TABLES:  # FontForge's, not worth reordering
        if tag in patched:
            del patched[tag]
    reorderGlyphs(patched, order)

    # zero-width marks and dots stay zero-width
    metrics = patched["hmtx"].metrics
    for index, glyph in enumerate(source.getGlyphOrder()):
        if source["hmtx"][glyph][0] == 0:
            metrics[order[index]] = (0, metrics[order[index]][1])

    # The copied tables keep the source's name IDs; the only patched records
    # from 256 up belonged to the tables dropped above.
    wanted = _layout_name_ids(source)
    patched["name"].names = (
        [r for r in patched["name"].names if r.nameID < 256]
        + [r for r in source["name"].names if r.nameID in wanted])

    for tag in _LAYOUT_TABLES:
        if tag in source.reader:
            table = DefaultTable(tag)
            table.data = source.reader[tag]
            patched[tag] = table
    patched.save(paths[1])
    return 0


def cmd_restore_trak(paths):
    if len(paths) != 2:
        sys.exit("font_meta.py: restore-trak takes SOURCE and PATCHED")
    source, patched = TTFont(paths[0]), TTFont(paths[1])
    if "trak" not in source:
        return 0
    upm, new_upm = source["head"].unitsPerEm, patched["head"].unitsPerEm
    if upm != new_upm:  # trak values are in font units
        sys.exit("font_meta.py: {}: unitsPerEm {} is not the source's {}".format(
            paths[1], new_upm, upm))
    trak, names = source["trak"], patched["name"]
    used = {r.nameID for r in names.names}
    free = (i for i in range(256, 32768) if i not in used)
    renumbered = {}
    for data in (trak.horizData, trak.vertData):
        for entry in data.values():
            old = entry.nameIndex
            if old not in renumbered:
                new = next(free)
                for r in source["name"].names:
                    if r.nameID == old:
                        names.setName(r.toUnicode(), new, r.platformID,
                                      r.platEncID, r.langID)
                renumbered[old] = new
            entry.nameIndex = renumbered[old]
    patched["trak"] = trak
    patched.save(paths[1])
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("version", "families"):
        p = sub.add_parser(name)
        p.add_argument("paths", nargs="+")
    for name in ("restore-layout", "restore-trak"):
        sub.add_parser(name).add_argument("paths", nargs=2)
    args = ap.parse_args()
    commands = {"version": cmd_version, "families": cmd_families,
                "restore-layout": cmd_restore_layout,
                "restore-trak": cmd_restore_trak}
    return commands[args.cmd](args.paths)


if __name__ == "__main__":
    sys.exit(main())
