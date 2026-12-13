#!/usr/bin/env python3
"""Fix Mage Guild's drawing library (Phasma.dll) for Mono (three changes, see below).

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

open(path, 'w', encoding='utf-8').write(il)
