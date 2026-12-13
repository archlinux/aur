#!/usr/bin/env python3
"""Fix Mage Guild's drawing library (Phasma.dll) for Mono (seven changes, see below).

Works on the IL text that monodis writes; the build reassembles it with ilasm.
Every change must match exactly, or the build stops.

1. Phasma draws into 16-bit (Format16bppRgb565) off-screen bitmaps. Mono's GDI+
   cannot draw onto those ("Not enough memory to complete operation"), so they
   become Format32bppRgb.

2. RLDisplay.MyGraphics creates the window's Graphics once and keeps it. On
   Windows that Graphics always covers the whole window, but under Mono it stays
   clipped to the size the window had when it was created. When the window then
   grows, everything past the old edge is never redrawn (for example the main
   menu's right-hand arrow stays behind). MyGraphics now makes a new Graphics
   whenever the window's client size has changed.

3. Character positions (see the comment at that change).

4. Speed: every cell drawn makes a new Graphics on the window's off-screen image
   and never disposes it (see the comment at that change).

5. Speed: character cells are drawn through PhasmaMono.GlyphCache (glyph-cache.cs)
   instead of Graphics.DrawString, which is slow under Mono.

6. Speed: Phasma.Tile takes its brushes from PhasmaMono.BrushCache instead of
   making two new SolidBrushes per cell.

7. Speed: RLWindow.SetCell skips redrawing a cell that would come out the same.
"""
import re
import sys

path = sys.argv[1]
il = open(path, encoding='utf-8').read()


def replace(old, new, count, what):
    global il
    found = il.count(old)
    if found != count:
        sys.exit(f'patch-phasma: {what}: expected {count} match(es), found {found}')
    il = il.replace(old, new)


# 1. 16-bit bitmaps -> 32-bit.
replace('ldc.i4 135174', 'ldc.i4 139273', 3, 'Format16bppRgb565 bitmaps')

# 2. Remember the size the Graphics was made for ...
G = '[System.Drawing]System.Drawing.Graphics'
SIZE = 'valuetype [System.Drawing]System.Drawing.Size'
CONTROL = '[System.Windows.Forms]System.Windows.Forms.Control'
replace(f'.field  private  class {G} myGraphics\n',
        f'.field  private  class {G} myGraphics\n'
        f'    .field  private  {SIZE} myGraphicsSize\n',
        1, 'myGraphics field')

# ... and make a new one when the window's size has changed.
body = re.compile(
    r'(instance default class \[System\.Drawing\]System\.Drawing\.Graphics get_MyGraphics \(\)  cil managed \n'
    r'    \{\n)(.*?)(\n    \} // end of method RLDisplay::get_MyGraphics)', re.S)
new_body = f'''\t.maxstack 3
\tldarg.0
\tldfld class {G} Phasma.RLDisplay::myGraphics
\tbrfalse.s CREATE
\tldarg.0
\tcall instance {SIZE} class {CONTROL}::get_ClientSize()
\tldarg.0
\tldfld {SIZE} Phasma.RLDisplay::myGraphicsSize
\tcall bool {SIZE}::op_Equality({SIZE}, {SIZE})
\tbrtrue.s DONE
CREATE:
\tldarg.0
\tldarg.0
\tcall instance class {G} class {CONTROL}::CreateGraphics()
\tstfld class {G} Phasma.RLDisplay::myGraphics
\tldarg.0
\tldarg.0
\tcall instance {SIZE} class {CONTROL}::get_ClientSize()
\tstfld {SIZE} Phasma.RLDisplay::myGraphicsSize
DONE:
\tldarg.0
\tldfld class {G} Phasma.RLDisplay::myGraphics
\tret'''
il, n = body.subn(lambda m: m.group(1) + new_body + m.group(3), il)
if n != 1:
    sys.exit(f'patch-phasma: get_MyGraphics: expected 1 match, found {n}')

# 3. Character positions. cellDef.DrawCell draws each character OffsetLeft (2)
#    pixels left of its cell, to cancel the padding Windows' GDI+ puts before
#    the text (about 1/6 em). Mono puts no padding there, so every character
#    lands 2 pixels early and its edge spills into the cell to the left, which is
#    never cleared (marks are left behind where menu arrows used to be). Draw
#    3 pixels further right, which places the characters where Windows does.
method = re.compile(
    r'(instance default void DrawCell \(class \[System\.Drawing\]System\.Drawing\.Graphics G, '
    r'class \[System\.Drawing\]System\.Drawing\.Font F, int32 xO, int32 yO, int32 tileW, int32 tileH, '
    r'int32 OL, int32 OT, bool useImages\)  cil managed.*?end of method cellDef::DrawCell)', re.S)
m = method.search(il)
if not m:
    sys.exit('patch-phasma: cellDef.DrawCell not found')
block = m.group(1)
glyph_x = re.compile(r'(\tIL_[0-9a-f]{4}:  ldarg\.s 7 ?\n\tIL_[0-9a-f]{4}:  sub ?\n)')
if len(glyph_x.findall(block)) != 1:
    sys.exit('patch-phasma: cellDef.DrawCell: expected 1 "x - OL", found %d' % len(glyph_x.findall(block)))
block = glyph_x.sub(lambda g: g.group(1) + '\tldc.i4.3\n\tadd\n', block)
il = il[:m.start(1)] + block + il[m.end(1):]

# 4. Speed. RLWindow.DrawCell and RLMinimap.DrawCell call Graphics.FromImage on
#    the window's off-screen image for every single cell and never dispose it.
#    The main menu's animated background redraws about 900 cells ten times a
#    second, so under Mono that is about 10,000 new Graphics a second: most of a
#    CPU core, and memory that keeps growing. Each window now keeps one Graphics
#    for its off-screen image and makes a new one only when the image is
#    replaced. The "draw now" path's temporary per-cell bitmap is disposed too.
IMAGE = '[System.Drawing]System.Drawing.Image'
replace(f'.field  family  class {IMAGE} myCachedImage\n',
        f'.field  family  class {IMAGE} myCachedImage\n'
        f'    .field  private  class {G} myCellGraphics\n'
        f'    .field  private  class {IMAGE} myCellGraphicsImage\n',
        1, 'myCachedImage field')

helper = f'''
    .method family hidebysig instance class {G} GetCellGraphics () cil managed
    {{
\t.maxstack 3
\tldarg.0
\tldfld class {IMAGE} Phasma.RLWindow::myCellGraphicsImage
\tldarg.0
\tldfld class {IMAGE} Phasma.RLWindow::myCachedImage
\tbeq.s DONE
\tldarg.0
\tldfld class {G} Phasma.RLWindow::myCellGraphics
\tbrfalse.s CREATE
\tldarg.0
\tldfld class {G} Phasma.RLWindow::myCellGraphics
\tcallvirt instance void class {G}::Dispose()
CREATE:
\tldarg.0
\tldarg.0
\tldfld class {IMAGE} Phasma.RLWindow::myCachedImage
\tcall class {G} class {G}::FromImage(class {IMAGE})
\tstfld class {G} Phasma.RLWindow::myCellGraphics
\tldarg.0
\tldarg.0
\tldfld class {IMAGE} Phasma.RLWindow::myCachedImage
\tstfld class {IMAGE} Phasma.RLWindow::myCellGraphicsImage
DONE:
\tldarg.0
\tldfld class {G} Phasma.RLWindow::myCellGraphics
\tret
    }}
'''
replace('  } // end of class Phasma.RLWindow\n', helper + '  } // end of class Phasma.RLWindow\n',
        1, 'end of class RLWindow')

from_image = re.compile(
    r'\tIL_[0-9a-f]{4}:  ldfld class \[System\.Drawing\]System\.Drawing\.Image Phasma\.RLWindow::myCachedImage ?\n'
    r'\tIL_[0-9a-f]{4}:  call class \[System\.Drawing\]System\.Drawing\.Graphics class \[System\.Drawing\]System\.Drawing\.Graphics::FromImage\(class \[System\.Drawing\]System\.Drawing\.Image\) ?\n')
def method_span(header, owner):
    """Start and end of the one method with this header whose end comment names owner."""
    spans = []
    for start in [m.start() for m in re.finditer(re.escape(header), il)]:
        end = il.index('} // end of method ', start)
        end = il.index('\n', end)
        if il[start:end].rstrip().endswith(f'end of method {owner}::DrawCell'):
            spans.append((start, end))
    if len(spans) != 1:
        sys.exit(f'patch-phasma: {owner}.DrawCell: expected 1 method, found {len(spans)}')
    return spans[0]


for owner in ('RLWindow', 'RLMinimap'):
    start, end = method_span('instance default void DrawCell (class Phasma.cellDef CD, bool updateNow)  cil managed', owner)
    block = il[start:end]
    block, n = from_image.subn(f'\tcall instance class {G} Phasma.RLWindow::GetCellGraphics()\n', block, count=1)
    if n != 1:
        sys.exit(f'patch-phasma: {owner}.DrawCell: FromImage(myCachedImage) not found')
    if owner == 'RLWindow':
        draw_now = re.compile(r'(\tIL_[0-9a-f]{4}:  callvirt instance void class \[System\.Drawing\]System\.Drawing\.Graphics::DrawImage'
                              r'\(class \[System\.Drawing\]System\.Drawing\.Image, int32, int32, int32, int32\) ?\n)')
        if len(draw_now.findall(block)) != 1:
            sys.exit('patch-phasma: RLWindow.DrawCell: expected 1 DrawImage')
        block = draw_now.sub(lambda d: d.group(1) +
                             f'\tldloc.s 4\n\tcallvirt instance void class {G}::Dispose()\n'
                             f'\tldloc.3\n\tcallvirt instance void class {IMAGE}::Dispose()\n', block)
    il = il[:start] + block + il[end:]

# 5. Speed. Each character cell is drawn with Graphics.DrawString, which under
#    Mono takes about 0.2 ms; the menu's background alone draws about 10,000 a
#    second. cellDef.DrawCell now calls PhasmaMono.GlyphCache.DrawString (built
#    from glyph-cache.cs), which takes the same arguments with the Graphics first,
#    draws each character once and then copies the image. The result is pixel
#    for pixel the same.
FONT = '[System.Drawing]System.Drawing.Font'
BRUSH = '[System.Drawing]System.Drawing.Brush'
replace('.assembly extern System.Drawing\n',
        '.assembly extern PhasmaMono\n{\n  .ver 1:0:0:0\n}\n.assembly extern System.Drawing\n',
        1, 'System.Drawing reference')
start = il.index('instance default void DrawCell (class [System.Drawing]System.Drawing.Graphics G, '
                 'class [System.Drawing]System.Drawing.Font F, int32 xO, int32 yO, int32 tileW, int32 tileH, '
                 'int32 OL, int32 OT, bool useImages)  cil managed')
end = il.index('end of method cellDef::DrawCell', start)
block = il[start:end]
old_call = f'callvirt instance void class {G}::DrawString(string, class {FONT}, class {BRUSH}, float32, float32)'
if block.count(old_call) != 1:
    sys.exit(f'patch-phasma: cellDef.DrawCell: expected 1 DrawString, found {block.count(old_call)}')
block = block.replace(old_call, f'call void class [PhasmaMono]PhasmaMono.GlyphCache::DrawString('
                                f'class {G}, string, class {FONT}, class {BRUSH}, float32, float32)')
il = il[:start] + block + il[end:]

# 6. Speed. Every Tile (one per cell set) makes two new SolidBrushes and nothing
#    disposes them: about 20,000 native objects a second for Mono's finalizer.
#    Tile now takes shared brushes from PhasmaMono.BrushCache. Because the brushes
#    are shared, its ForeColor/BackColor setters swap in the cached brush for the
#    new colour instead of recolouring the brush in place. Nothing outside Tile
#    can reach the brushes (the fields are internal to Phasma).
SOLID = '[System.Drawing]System.Drawing.SolidBrush'
COLOR = 'valuetype [System.Drawing]System.Drawing.Color'
start = il.index('.class public auto ansi beforefieldinit Tile')
end = il.index('} // end of class Phasma.Tile', start)
block = il[start:end]
new_brush = f'newobj instance void class {SOLID}::\'.ctor\'({COLOR})'
if block.count(new_brush) != 2:
    sys.exit(f'patch-phasma: Tile: expected 2 new SolidBrush, found {block.count(new_brush)}')
block = block.replace(new_brush, f'call class {SOLID} class [PhasmaMono]PhasmaMono.BrushCache::Get({COLOR})')
for field in ('foreBrush', 'backBrush'):
    setter = re.compile(
        rf'\tIL_[0-9a-f]{{4}}:  ldfld class \[System\.Drawing\]System\.Drawing\.SolidBrush Phasma\.Tile::{field} ?\n'
        rf'\tIL_[0-9a-f]{{4}}:  ldarg\.1 ?\n'
        rf'\tIL_[0-9a-f]{{4}}:  callvirt instance void class \[System\.Drawing\]System\.Drawing\.SolidBrush::set_Color\(valuetype \[System\.Drawing\]System\.Drawing\.Color\) ?\n')
    block, n = setter.subn(f'\tldarg.1\n\tcall class {SOLID} class [PhasmaMono]PhasmaMono.BrushCache::Get({COLOR})\n'
                           f'\tstfld class {SOLID} Phasma.Tile::{field}\n', block)
    if n != 1:
        sys.exit(f'patch-phasma: Tile: expected 1 {field} colour setter, found {n}')
if 'SolidBrush::set_Color' in il[:start] + block + il[end:]:
    sys.exit('patch-phasma: a SolidBrush is still recoloured somewhere')
il = il[:start] + block + il[end:]

# 7. Speed. The menu redraws its text, and much of its background, with exactly
#    what is already there, ten times a second. RLWindow.SetCell now returns early
#    when the cell already holds just one tile that draws the same (same character,
#    brushes and image; with change 6 the same colour means the same brush), as
#    long as the caller did not ask for an immediate screen update and the old
#    tile is a different object (a tile changed in place must still be redrawn).
#    It reads Tile's image field, not its Image property, which renders a new
#    picture of the character for tiles without one.
TILE = 'class Phasma.Tile'
LIST = 'class [mscorlib]System.Collections.Generic.List`1<class Phasma.Tile>'
is_same = f'''
    .method assembly hidebysig instance bool DrawsSameAs ({TILE} t) cil managed
    {{
\t.maxstack 3
\t.locals init ({TILE} V_0)
\tldarg.0
\tldfld {LIST} Phasma.cellDef::tileStack
\tcallvirt instance int32 {LIST}::get_Count()
\tldc.i4.1
\tbne.un.s NO
\tldarg.0
\tldfld {LIST} Phasma.cellDef::tileStack
\tldc.i4.0
\tcallvirt instance !0 {LIST}::get_Item(int32)
\tstloc.0
\tldloc.0
\tbrfalse.s NO
\tldloc.0
\tldarg.1
\tbeq.s NO
\tldloc.0
\tcallvirt instance char {TILE}::get_Symbol()
\tldarg.1
\tcallvirt instance char {TILE}::get_Symbol()
\tbne.un.s NO
\tldloc.0
\tldfld class {SOLID} Phasma.Tile::foreBrush
\tldarg.1
\tldfld class {SOLID} Phasma.Tile::foreBrush
\tbne.un.s NO
\tldloc.0
\tldfld class {SOLID} Phasma.Tile::backBrush
\tldarg.1
\tldfld class {SOLID} Phasma.Tile::backBrush
\tbne.un.s NO
\tldloc.0
\tldfld class {IMAGE} Phasma.Tile::image
\tldarg.1
\tldfld class {IMAGE} Phasma.Tile::image
\tbne.un.s NO
\tldc.i4.1
\tret
NO:
\tldc.i4.0
\tret
    }}
'''
replace(f'    .field  private  class {IMAGE} image\n', f'    .field  assembly  class {IMAGE} image\n',
        1, 'Tile.image field (made readable inside Phasma)')
replace('  } // end of class Phasma.cellDef\n', is_same + '  } // end of class Phasma.cellDef\n', 1, 'end of class cellDef')

start = il.index('instance default void SetCell (int32 x, int32 y, class Phasma.Tile T, bool updateNow)  cil managed')
end = il.index('} // end of method ', start)
if not il[start:il.index('\n', end)].rstrip().endswith('end of method RLWindow::SetCell'):
    sys.exit('patch-phasma: RLWindow.SetCell(x, y, Tile, bool) is not the first such method')
block = il[start:end]
fetch = re.compile(r'(\tIL_[0-9a-f]{4}:  call instance class Phasma\.cellDef class Phasma\.RLWindow::FetchOrCreateCell\(int32, int32\) ?\n'
                   r'\tIL_[0-9a-f]{4}:  stloc\.0 ?\n)')
block, n = fetch.subn(lambda m: m.group(1) +
                      '\tldarg.s 4\n\tbrtrue.s DRAWCELL\n\tldloc.0\n\tldarg.3\n'
                      f'\tcallvirt instance bool class Phasma.cellDef::DrawsSameAs({TILE})\n'
                      '\tbrfalse.s DRAWCELL\n\tret\nDRAWCELL:\n', block)
if n != 1:
    sys.exit(f'patch-phasma: RLWindow.SetCell: expected 1 FetchOrCreateCell, found {n}')
il = il[:start] + block + il[end:]

open(path, 'w', encoding='utf-8').write(il)
