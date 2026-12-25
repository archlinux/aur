#!/usr/bin/env python3
"""Change the three WeCom files that do not work with the patched Wine. Usage: patch-client.py CLIENTDIR

Every change is found by its instructions. If they are not there exactly once, nothing is written and the build stops.
"""
from pathlib import Path
import re
import struct
import sys


def only(matches, what):
    matches = list(matches)
    if len(matches) != 1:
        sys.exit(f'{what}: expected one match, found {len(matches)}')
    return matches[0]


def cef_pages(image):
    """Accept copy-on-write pages.

    V8 makes a page read-only and insists that it was PAGE_READWRITE (4) before. When Wine shares one copy of libcef.dll
    between all CEF processes, the page is PAGE_WRITECOPY (8), and the process aborts. Later V8 versions accept both.
    Sharing saves about 170 MB per process.
    """
    # call [VirtualProtect]; test eax,eax; ...; cmp dword [ebp+x],4; jne abort
    call = re.compile(rb'\xff\x15....\x85\xc0', re.S)

    def aborts(match):
        target = match.end() + int.from_bytes(match[2], 'little', signed=True)
        return image[target:target + 3] == b'\xcc\x0f\x0b' and call.search(image, match.start() - 24, match.start())

    match = only(filter(aborts, re.finditer(rb'\x83\xbd(....)\x04\x0f\x85(....)', image, re.S)), 'libcef.dll')
    # test byte [ebp+x],12; je abort -- the same length, so the jump distance stays the same
    image[match.start():match.end()] = b'\xf6\x85' + match[1] + b'\x0c\x0f\x84' + match[2]


def cef_input(image):
    """Let Chromium talk to input methods through IMM32 instead of the Text Services Framework (TSF).

    Wine's TSF does not pass on where the caret is, so the candidate window stayed in the corner of the window. The option
    --disable-features=TSFImeSupport does not reach the web pages: WXWorkWeb.exe replaces it with a list of its own.
    """
    name = only(re.finditer(rb'\0TSFImeSupport\0', image), 'libcef.dll, TSF').start() + 1
    pe, = struct.unpack_from('<I', image, 0x3c)
    count, = struct.unpack_from('<H', image, pe + 6)
    base, = struct.unpack_from('<I', image, pe + 52)
    first = pe + 24 + struct.unpack_from('<H', image, pe + 20)[0]
    for header in range(first, first + 40 * count, 40):
        _, address, raw_size, raw = struct.unpack_from('<IIII', image, header + 8)
        if raw <= name < raw + raw_size:
            break
    else:
        sys.exit('libcef.dll: TSFImeSupport is outside of all sections')
    # base::Feature: name, default state (1 = enabled), cached value
    feature = struct.pack('<III', base + address + name - raw, 1, 0)
    image[only(re.finditer(re.escape(feature), image), 'libcef.dll, TSF').start() + 4] = 0


def wemail(image):
    """Create the hidden 1x1 MonitorWidget with Qt::WindowDoesNotAcceptFocus, or it takes the focus from other windows."""
    # push Tool | FramelessWindowHint | WindowStaysOnTopHint
    match = only(re.finditer(rb'\x68\x0b\x08\x04\x00', image), 'WeMail.exe')
    image[match.start() + 3] |= 0x20


def qwindows(image):
    """Let Qt's platform plugin turn that flag into WS_EX_NOACTIVATE, which this Qt version does not do."""
    pe, = struct.unpack_from('<I', image, 0x3c)
    header = pe + 24 + struct.unpack_from('<H', image, pe + 20)[0]  # the first section, .text
    size, _, raw_size, raw = struct.unpack_from('<IIII', image, header + 8)
    # test dword [esp+0x2c],Qt::WindowTransparentForInput
    test = b'\xf7\x44\x24\x2c\x00\x00\x08\x00'
    start = only(re.finditer(re.escape(test), image[:raw + size]), 'qwindows.dll').start()
    stub = raw + size
    code = (b'\xf7\x06\x00\x00\x20\x00'          # test dword [esi],Qt::WindowDoesNotAcceptFocus
            b'\x74\x07'                          # je +7
            b'\x81\x4e\x10\x00\x00\x00\x08'      # or dword [esi+0x10],WS_EX_NOACTIVATE
            + test)
    code += b'\xe9' + struct.pack('<i', start + len(test) - (stub + len(code) + 5))
    if size + len(code) > raw_size or any(image[stub:stub + len(code)]):
        sys.exit('qwindows.dll: no room after the code')
    image[stub:stub + len(code)] = code
    image[start:start + len(test)] = b'\xe9' + struct.pack('<i', stub - start - 5) + b'\x90' * 3
    struct.pack_into('<I', image, header + 8, size + len(code))


if __name__ == '__main__':
    client = Path(sys.argv[1])
    results = {}
    for name, changes in (('compatible_web/libcef.dll', (cef_pages, cef_input)), ('wemail/WeMail.exe', (wemail,)),
                          ('wemail/platforms/qwindows.dll', (qwindows,))):
        results[client / name] = image = bytearray((client / name).read_bytes())
        for change in changes:
            change(image)
    for path, image in results.items():
        path.write_bytes(image)
        print('patched', path.name)
