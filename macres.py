"""Minimal AppleDouble + Mac resource fork reader and icon converter."""
import struct, zlib

def appledouble(path):
    d = open(path, 'rb').read()
    n = struct.unpack('>H', d[24:26])[0]
    ents = {}
    for i in range(n):
        eid, off, ln = struct.unpack('>III', d[26 + 12 * i:38 + 12 * i])
        ents[eid] = d[off:off + ln]
    return ents

def resources(fork):
    doff, moff, dlen, mlen = struct.unpack('>IIII', fork[:16])
    m = fork[moff:moff + mlen]
    tlo, nlo = struct.unpack('>HH', m[24:28])
    nt = struct.unpack('>H', m[tlo:tlo + 2])[0] + 1
    out = {}
    for i in range(nt):
        t, cnt, ro = struct.unpack('>4sHH', m[tlo + 2 + 8 * i:tlo + 10 + 8 * i])
        for j in range(cnt + 1):
            rid, no, a, o3 = struct.unpack('>hHB3s', m[tlo + ro + 12 * j:tlo + ro + 12 * j + 8])
            off = int.from_bytes(o3, 'big')
            ln = struct.unpack('>I', fork[doff + off:doff + off + 4])[0]
            out[(t.decode('mac_roman'), rid)] = fork[doff + off + 4:doff + off + 4 + ln]
    return out

def mac_clut8():
    """Standard Macintosh 8-bit system palette."""
    pal = []
    lv = [0xFF, 0xCC, 0x99, 0x66, 0x33, 0x00]
    for r in lv:
        for g in lv:
            for b in lv:
                pal.append((r, g, b))
    pal = pal[:215]  # black comes last
    ramp = [0xEE, 0xDD, 0xBB, 0xAA, 0x88, 0x77, 0x55, 0x44, 0x22, 0x11]
    pal += [(v, 0, 0) for v in ramp] + [(0, v, 0) for v in ramp] + [(0, 0, v) for v in ramp] + [(v, v, v) for v in ramp]
    pal.append((0, 0, 0))
    return pal

def icon_rgba(icl8, icn, size=32):
    """32x32 icl8 pixels + ICN# mask -> RGBA bytes."""
    pal = mac_clut8()
    mask = icn[128:256]
    out = bytearray()
    for y in range(size):
        for x in range(size):
            on = (mask[y * 4 + x // 8] >> (7 - x % 8)) & 1
            r, g, b = pal[icl8[y * size + x]]
            out += bytes((r, g, b, 255 if on else 0))
    return bytes(out)

def scale_nearest(rgba, w, h, f):
    out = bytearray()
    for y in range(h * f):
        row = rgba[(y // f) * w * 4:(y // f + 1) * w * 4]
        out += b''.join(row[x * 4:x * 4 + 4] * f for x in range(w))
    return bytes(out)

def write_png(path, w, h, rgba):
    raw = b''.join(b'\0' + rgba[y * w * 4:(y + 1) * w * 4] for y in range(h))
    c = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    with open(path, 'wb') as f:
        f.write(b'\x89PNG\r\n\x1a\n' + c(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0))
                + c(b'IDAT', zlib.compress(raw, 9)) + c(b'IEND', b''))
