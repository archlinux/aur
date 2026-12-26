#!/usr/bin/env python3
"""Draw a wallpaper SVG from a theme's colors.toml. Usage: draw.py <design> <colors.toml> <out.svg>"""
import math, random, sys, tomllib

W, H = 3840, 2160

def rgb(c): c = c.lstrip("#"); return [int(c[i:i + 2], 16) for i in (0, 2, 4)]
def mix(a, b, t): return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(rgb(a), rgb(b)))
def lum(c): r, g, b = rgb(c); return (.2126 * r + .7152 * g + .0722 * b) / 255
def path(pts, close=False): return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + ("Z" if close else "")
def grad(i, stops, vert=True):
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{0 if vert else 1}" y2="{1 if vert else 0}">{s}</linearGradient>'

def tide(c, middle=None):
    """Moon over layered swells. A shell can rise out of the middle of them."""
    bg, ac, hi = c["background"], c["accent"], mix(c["magenta"], c["foreground"], .55)
    rnd = random.Random(bg + "tide"); swell = rnd.uniform(0, 9)
    mx, my, mr = W * rnd.choice((.24, .32, .5, .68, .76)), H * rnd.uniform(.28, .40), rnd.uniform(150, 260)
    if middle: mx = W * .80 if middle[1] < .5 else W * .20
    o = [f'<defs>{grad("sky", [(0, mix(bg, "#000000", .25), 1), (.62, mix(bg, hi, .30), 1), (1, mix(bg, ac, .45), 1)])}'
         f'<radialGradient id="glow"><stop offset="0" stop-color="{mix(hi, "#ffffff", .4)}" stop-opacity=".42"/><stop offset="1" stop-color="{hi}" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#sky)"/>',
         f'<circle cx="{mx}" cy="{my}" r="1000" fill="url(#glow)"/>',
         f'<circle cx="{mx}" cy="{my}" r="{mr}" fill="{mix(hi, "#ffffff", .62)}"/>']
    n = 8
    for i in range(n):
        t = i / (n - 1)
        y0, amp, k = H * (.56 + .40 * t ** 1.15), 26 + 74 * t, 5.2 - 3.0 * t
        pts = [(x, y0 + amp * (math.sin(k * x / W * math.tau + i * 1.9 + swell) + .45 * math.sin(k * 1.9 * x / W * math.tau + i * 3.1 - swell))) for x in range(0, W + 25, 24)]
        col = mix(mix(bg, ac, .52), mix(bg, "#000000", .35), t ** .8)
        o.append(f'<path d="{path(pts + [(W, H), (0, H)], True)}" fill="{col}"/>')
        o.append(f'<path d="{path(pts)}" fill="none" stroke="{mix(col, hi, .5)}" stroke-width="{2 + 2 * t:.1f}" stroke-opacity="{.75 - .5 * t:.2f}"/>')
        if middle and i == 3: o += middle[0]
    return o

def scallop(c):
    """One large scallop shell built from ribs."""
    bg, cols = c["background"], [c["blue"], c["accent"], c["magenta"]]
    cx, cy, R, n = W * .5, H * .86, 1330, 27
    o = [f'<defs><radialGradient id="halo" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{R * 1.35}"><stop offset="0" stop-color="{cols[2]}" stop-opacity=".20"/><stop offset="1" stop-color="{cols[2]}" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="{bg}"/><rect width="{W}" height="{H}" fill="url(#halo)"/>']
    a0, a1 = math.radians(198), math.radians(342)
    def colour(t): return mix(cols[0], cols[1], t * 2) if t < .5 else mix(cols[1], cols[2], t * 2 - 1)
    def edge(a, s):
        t = (a - a0) / (a1 - a0)
        return s * R * (.80 + .20 * math.sin(math.pi * t)) * (1 + .022 * abs(math.sin(n * math.pi * t)) * s)
    for j in range(1, 15):
        s = (j / 14) ** .8
        pts = [(cx + edge(a, s) * math.cos(a), cy + edge(a, s) * math.sin(a)) for a in (a0 + (a1 - a0) * i / 540 for i in range(541))]
        o.append(f'<path d="{path(pts)}" fill="none" stroke="{mix(bg, colour(s), .35 + .5 * s)}" stroke-width="{1.5 + 3.5 * s:.1f}"/>')
    for i in range(n + 1):
        t = i / n; a = a0 + (a1 - a0) * t
        o.append(f'<path d="{path([(cx, cy), (cx + edge(a, 1) * math.cos(a), cy + edge(a, 1) * math.sin(a))])}" stroke="{colour(t)}" stroke-width="5" stroke-linecap="round" stroke-opacity=".85"/>')
    return o

def contours(c):
    """Tide-pool contour lines."""
    bg, lo, hi = c["background"], c["green"], c["cyan"]
    rnd = random.Random(bg)   # every theme gets its own pool
    blobs = [(rnd.uniform(-.1, 1.1) * W, rnd.uniform(-.1, 1.1) * H, rnd.uniform(330, 860), rnd.choice((-1, 1, 1)) * rnd.uniform(.5, 1)) for _ in range(17)]
    s = 20; nx, ny = W // s + 1, H // s + 1
    f = [[sum(a * math.exp(-((x * s - bx) ** 2 + (y * s - by) ** 2) / (2 * r * r)) for bx, by, r, a in blobs) for x in range(nx)] for y in range(ny)]
    lo_v, hi_v = min(map(min, f)), max(map(max, f)); N = 22
    o = [f'<rect width="{W}" height="{H}" fill="{bg}"/>']
    for k in range(1, N):
        v = lo_v + (hi_v - lo_v) * k / N; links = {}
        for y in range(ny - 1):
            for x in range(nx - 1):
                q = [(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)]; hit = []
                for (ax, ay), (bx, by) in zip(q, q[1:] + q[:1]):
                    fa, fb = f[ay][ax], f[by][bx]
                    if (fa > v) != (fb > v):
                        t = (v - fa) / (fb - fa); hit.append((round((ax + (bx - ax) * t) * s, 1), round((ay + (by - ay) * t) * s, 1)))
                for p, r in zip(hit[::2], hit[1::2]): links.setdefault(p, []).append(r); links.setdefault(r, []).append(p)
        d = ""
        for start in sorted(links, key=lambda p: len(links[p])):
            line = [start]
            while links[line[-1]]:
                nxt = links[line[-1]].pop(); links[nxt].remove(line[-1]); line.append(nxt)
            if len(line) > 1: d += path(line)
        t = k / N; major = k % 5 == 0
        o.append(f'<path d="{d}" fill="none" stroke="{mix(bg, mix(lo, hi, t), .62 if major else .30)}" stroke-width="{6 if major else 3}" stroke-linejoin="round"/>')
    return o

def bez(*p, n=8):
    k = len(p) - 1
    return [tuple(sum(math.comb(k, i) * (1 - t) ** (k - i) * t ** i * q[d] for i, q in enumerate(p)) for d in (0, 1)) for t in (j / n for j in range(n))]

# Aperture of a knobbed whelk as (distance from axis, distance below shoulder): suture, shoulder, belly, canal, columella.
SECTION = (bez((.46, -.20), (.72, -.17), (.93, -.10), (1, 0), n=6) + bez((1, 0), (1.02, .34), (.92, .62), (.62, .98), n=9)
           + bez((.62, .98), (.36, 1.30), (.24, 1.62), (.19, 2.12), n=7) + bez((.19, 2.12), (.15, 2.19), (.07, 2.19), (.03, 2.12), n=3)
           + bez((.03, 2.12), (.02, 1.5), (.03, .9), (.16, .45), n=6) + bez((.16, .45), (.24, .15), (.30, -.05), (.46, -.20), n=5))

def shell(c, view, cx, cy, size, tilt):
    """Faceted knobbed whelk: SECTION swept along a shrinking helix (Raup's shell model)."""
    bg, base, deep = c["background"], c["blue"], c["magenta"]
    light_theme = lum(bg) > .5
    if light_theme: base = mix(base, bg, .30)
    dark = mix(base, "#000000", .45) if light_theme else mix(bg, base, .28)
    hi = mix(base, "#ffffff", .72) if light_theme else mix(c["cyan"], c["foreground"], .55)
    per, turns, knobs, m, apex = 34, 6, 8.5, len(SECTION), .62   # a half knob per turn staggers the rows
    k, tilt = math.log(1.86) / math.tau, math.radians(tilt)
    def knob(i): return max(0, math.cos(math.tau * (i / per * knobs + .5) / 1)) ** 2 if i > 1 else 0
    def point(i, j):
        th = -i * math.tau / per; s = math.exp(k * th); r, z = SECTION[j % m]
        near = math.exp(-((r - 1) ** 2 + (z + .01) ** 2) / .035); K = knob(i)
        r, z = r + .20 * K * near + .025 * K * max(0, 1 - abs(z - .45) / .55), z - .13 * K * near
        return r * s * math.cos(th), r * s * math.sin(th), (z + apex) * s
    def screen(q):
        x, y = (q[0], q[2] - 1.38) if view == "side" else (q[0], q[1])
        return cx + size * (x * math.cos(tilt) - y * math.sin(tilt)), cy + size * (x * math.sin(tilt) + y * math.cos(tilt))
    depth = (lambda q: q[1]) if view == "side" else (lambda q: -q[2])
    eye = (0, 1, 0) if view == "side" else (0, 0, -1)
    lamp = (-.50, .58, -.64) if view == "side" else (-.52, -.50, -.69)
    faces = []
    for i in range(per * turns):
        for j in range(m):
            q = [point(i, j), point(i + 1, j), point(i + 1, j + 1), point(i, j + 1)]
            u, v = [q[2][n] - q[0][n] for n in range(3)], [q[3][n] - q[1][n] for n in range(3)]
            n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
            l = math.sqrt(sum(a * a for a in n)) or 1
            if sum(a * b for a, b in zip(n, eye)) < 0: n = [-a for a in n]
            t = max(0, sum(a / l * b for a, b in zip(n, lamp))) ** 1.1
            col = mix(dark, base, t * 1.8) if t < .5556 else mix(base, hi, min(1, (t - .5556) / .40))
            z = SECTION[j][1]
            if j < 5: col = mix(col, mix(dark, "#000000", .45), (.80, .58, .34, .16, .05)[j])            # shade the seam between turns
            streak = max(knob(i), knob(i + 1)) * max(0, 1 - abs(z - .22) / .62) * (.55 if j > 4 else .25)   # colour flares below the knobs
            faces.append((sum(map(depth, q)) / 4, [screen(a) for a in q], mix(col, mix(deep, dark, .30), streak), None))
    if view == "side":
        rim = [point(0, j) for j in range(m)]
        ax, az = .30, 1.05
        for g in range(12):                                                 # the mouth darkens towards the columella
            f = 1 - g * .072
            pts = [screen((ax + (a[0] - ax) * f, 0, az + (a[2] - az) * f)) for a in rim]
            inner = mix(hi, deep, .30) if g else hi
            faces.append((-1e-3 + g * 1e-5, pts, mix(inner, mix(dark, "#000000", .35), max(0, (g - 1) / 10) ** .8), hi if not g else None))
    o = []
    for _, pts, col, edge in sorted(faces, key=lambda f: f[0]):
        o.append(f'<path d="{path(pts, True)}" fill="{col}" stroke="{edge or mix(col, hi, .16)}" stroke-width="{5 if edge else 1.5}" stroke-linejoin="round"/>')
    return o

def glow(c, cx, cy, r):
    bg, a = c["background"], c["blue"]
    down = .05 if lum(bg) > .5 else .14
    return [f'<defs>{grad("wbg", [(0, mix(bg, "#000000", down), 1), (1, mix(bg, a, .14), 1)])}<radialGradient id="wglow"><stop offset="0" stop-color="{a}" stop-opacity=".22"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#wbg)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#wglow)"/>']

def currents(c, cx=None, cy=None, r=None):
    """Drifting lines, bunching where two flows meet."""
    bg, a, b = c["background"], c["blue"], c["magenta"]
    rnd = random.Random(bg + "currents"); f = [(rnd.uniform(.5, 1.5), rnd.uniform(0, 7), rnd.uniform(.4, 1.1)) for _ in range(3)]
    o = [f'<rect width="{W}" height="{H}" fill="{bg}"/>']; n = 46
    for i in range(n):
        t = i / (n - 1); pts = []
        for x in range(-20, W + 41, 30):
            u = x / W
            y = H * (.16 + .80 * t) + sum(150 * w * math.sin(k * math.tau * u + p + t * (2.2 + w)) for k, p, w in f) * (.35 + .65 * math.sin(math.pi * (u * .8 + .1)))
            pts.append((x, y))
        o.append(f'<path d="{path(pts)}" fill="none" stroke="{mix(bg, mix(a, b, t), .22 + .60 * math.sin(math.pi * t) ** 1.5)}" stroke-width="{2 + 3 * math.sin(math.pi * t):.1f}"/>')
    return o

def ripples(c, cx=None, cy=None, r=None):
    """Rings spreading from one point, or from three drops when it is the whole picture."""
    bg, a, b = c["background"], c["blue"], c["cyan"]
    rnd = random.Random(bg + "ripples")
    drops = [(cx, cy, 1)] if cx else [(W * rnd.uniform(.15, .4), H * rnd.uniform(.5, .8), 1), (W * rnd.uniform(.6, .85), H * rnd.uniform(.3, .6), .75), (W * rnd.uniform(.4, .65), H * rnd.uniform(.75, 1), .5)]
    o = [f'<rect width="{W}" height="{H}" fill="{bg}"/>']
    for x, y, s in drops:
        for i in range(1, 34):
            t = i / 34
            o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s * 2500 * t ** 1.25:.0f}" fill="none" stroke="{mix(a, b, t)}" stroke-opacity="{.60 * (1 - t) ** 1.4 + .03:.2f}" stroke-width="{5.5 - 3.5 * t:.1f}"/>')
    return o

def moon(c, cx, cy, r):
    """A large plain disc behind the shell."""
    bg, a = c["background"], c["blue"]
    return [f'<defs>{grad("mbg", [(0, mix(bg, "#000000", .12), 1), (1, mix(bg, a, .10), 1)])}{grad("disc", [(0, mix(bg, a, .42), 1), (1, mix(bg, a, .10), 1)])}</defs>'
            f'<rect width="{W}" height="{H}" fill="url(#mbg)"/><circle cx="{cx}" cy="{H * .5}" r="860" fill="url(#disc)"/>']

def faint(o, k): return [o[0], f'<g opacity="{k}">', *o[1:], '</g>']

def scene(c, view, x, y, size, tilt, back):
    """A shell placed on a backdrop. x and y are fractions of the canvas."""
    s = shell(c, view, W * x, H * y, size, tilt)
    if back == "tide": return tide(c, (s, x))
    if back == "contours": return faint(contours(c), .55) + s
    if back == "scales": return faint(scales(c), .75) + s
    return globals()[back](c, W * x, H * y, 1400) + s

def scales(c):
    """Overlapping scallops, fading upward."""
    bg, fg, ac = c["background"], c["foreground"], c["accent"]
    r = 240; o = [f'<rect width="{W}" height="{H}" fill="{bg}"/>']
    rows = int(H / (r / 2)) + 4
    for j in range(rows):
        y = j * r / 2; t = max(0, min(1, (y / H - .12) / .9))
        for i in range(-1, int(W / (2 * r)) + 2):
            x = i * 2 * r + (r if j % 2 else 0)
            for k in range(5):
                q = 1 - k * .19
                o.append(f'<circle cx="{x}" cy="{y + r}" r="{r * q:.1f}" fill="{mix(bg, mix(fg, ac, .25), (.015 + .035 * k) * t)}" stroke="{mix(bg, fg, .04 + .20 * t)}" stroke-width="2.5"/>')
    return o

if __name__ == "__main__":
    design, colors, out = sys.argv[1:]   # a pattern name, or "scene:view,x,y,size,tilt,backdrop"
    with open(colors, "rb") as fh: c = tomllib.load(fh)
    if design.startswith("scene:"):
        view, *n, back = design[6:].split(","); draw = scene(c, view, *map(float, n), back)
    else: draw = globals()[design](c)
    open(out, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">' + "".join(draw) + "</svg>\n")
