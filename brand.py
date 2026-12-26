#!/usr/bin/env python3
"""Put the Whelk mark where the shell draws Omarchy's logo. Usage: brand.py whelk.svg <omarchy tree>"""
import re, sys
from pathlib import Path
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

mark, root = Path(sys.argv[1]), Path(sys.argv[2])
d = re.search(r' d="([^"]+)"', mark.read_text())[1]
rings = [[tuple(map(float, p.split())) for p in ring.split("L")] for ring in re.findall(r"M([^Z]+)Z", d)]   # 100x100, y down
xs, ys = zip(*(p for ring in rings for p in ring))
left, top, width, height = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)

def area(ring): return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:] + ring[:1]))

# Icon font: U+E900 is the bar and menu symbol. Keep its advance width and box.
path = root / "default/fonts/omarchy/omarchy.ttf"
font = TTFont(path); name = font.getBestCmap()[0xE900]
box = BoundsPen(font.getGlyphSet()); font.getGlyphSet()[name].draw(box); x0, y0, x1, y1 = box.bounds
s = min((x1 - x0) / width, (y1 - y0) / height)
ox, oy = (x0 + x1 - s * width) / 2, (y0 + y1 + s * height) / 2
pen = TTGlyphPen(None); outer = max(rings, key=lambda r: abs(area(r)))
for ring in rings:
    pts = [(round(ox + s * (x - left)), round(oy - s * (y - top))) for x, y in ring]
    if (area(pts) > 0) == (ring is outer): pts.reverse()      # TrueType fills clockwise outlines
    pen.moveTo(pts[0]); [pen.lineTo(p) for p in pts[1:]]; pen.closePath()
font["glyf"][name] = pen.glyph(); font["glyf"][name].recalcBounds(font["glyf"])
font["hmtx"][name] = (font["hmtx"][name][0], font["glyf"][name].xMin)
font.save(path)

# Startup cover: the drawing area is 1215x285.
path = root / "default/splash/ui/Logo.qml"; qml = path.read_text(); s = 285 / height; ox = (1215 - s * width) / 2
new = "".join("M" + "L".join(f"{ox + s * (x - left):.1f} {s * (y - top):.1f}" for x, y in ring) + "z" for ring in rings)
qml, n = re.subn(r'(readonly property string wordmarkPath: ")[^"]*"', lambda m: m[1] + new + '"', qml)
qml, k = re.subn(r"// The Omarchy wordmark from logo\.svg", "// The Whelk mark", qml)
if (n, k) != (1, 1): sys.exit("Logo.qml changed upstream; review brand.py")
path.write_text(qml)
