# SPDX-License-Identifier: MIT
# XMG Control Center - software keyboard animations (per-key, 16 x 6 matrix, row 0 = bottom).
# render(profile, t, ctx) returns {(row, col): (r, g, b)} for every position. The xmg-ccd service
# streams the frames to the keyboard; the app draws the same frames as a live preview.
import colorsys
import math
import os
import random
import time

ROWS, COLS = 6, 16
FPS = 20

# name: (title, description, parameters it uses)
EFFECTS = {
    "spectrum":    ("Spectrum cycle", "The whole keyboard glides through every colour.", ("speed", "random")),
    "rainbow_wave": ("Rainbow wave", "A smooth rainbow sweeping across the keys.", ("speed", "direction", "random")),
    "color_wave":  ("Colour wave", "Two colours rolling across the keyboard.", ("speed", "direction", "rgb", "rgb2", "random")),
    "color_shift": ("Colour shift", "Slow cross-fade between two colours.", ("speed", "rgb", "rgb2", "random")),
    "starlight":   ("Starlight", "Random keys twinkle on a background colour.", ("speed", "rgb", "rgb2", "random")),
    "matrix":      ("Digital rain", "Drops falling down the columns.", ("speed", "rgb", "rgb2", "random")),
    "fire":        ("Fire", "Flickering flames rising from the bottom row.", ("speed", "random")),
    "ocean":       ("Ocean", "Flowing water in two colours.", ("speed", "rgb", "rgb2", "random")),
    "aurora_flow": ("Aurora", "Northern-light ribbons drifting over the keys.", ("speed", "random")),
    "scanner":     ("Scanner", "A light bar sweeping left and right.", ("speed", "rgb", "rgb2", "random")),
    "rings":       ("Ripple rings", "Rings spreading from the centre.", ("speed", "rgb", "rgb2", "random")),
    "heartbeat":   ("Heartbeat", "A double pulse, like a heartbeat.", ("speed", "rgb", "rgb2", "random")),
    "police":      ("Siren", "Alternating halves, like emergency lights.", ("speed", "rgb", "rgb2", "random")),
    "cpu_temp":    ("CPU temperature", "Green when cool, yellow when warm, red when hot.", ("rgb", "random")),
    "cpu_load":    ("CPU load meter", "The number and F rows fill up with the CPU load.", ("rgb", "rgb2", "random")),
    "battery":     ("Battery meter", "The F row shows the battery level, red when low.", ("rgb", "rgb2", "random")),
}
DEFAULTS = {
    "spectrum": {"speed": 4}, "rainbow_wave": {"speed": 5, "direction": "right"},
    "color_wave": {"speed": 5, "direction": "right", "rgb": [141, 198, 63], "rgb2": [0, 90, 255]},
    "color_shift": {"speed": 3, "rgb": [141, 198, 63], "rgb2": [0, 200, 255]},
    "starlight": {"speed": 5, "rgb": [255, 255, 255], "rgb2": [0, 12, 30], "random": True},
    "matrix": {"speed": 6, "rgb": [60, 255, 40], "rgb2": [0, 6, 0]},
    "fire": {"speed": 6}, "ocean": {"speed": 4, "rgb": [0, 230, 255], "rgb2": [0, 20, 140]},
    "aurora_flow": {"speed": 3}, "scanner": {"speed": 5, "rgb": [255, 20, 0], "rgb2": [12, 0, 0]},
    "rings": {"speed": 5, "rgb": [141, 198, 63], "rgb2": [0, 0, 0], "random": False},
    "heartbeat": {"speed": 4, "rgb": [255, 0, 40], "rgb2": [20, 0, 4]},
    "police": {"speed": 6, "rgb": [255, 0, 0], "rgb2": [0, 40, 255]},
    "cpu_temp": {"rgb": [141, 198, 63]}, "cpu_load": {"rgb": [141, 198, 63], "rgb2": [8, 20, 8]},
    "battery": {"rgb": [141, 198, 63], "rgb2": [8, 20, 8]},
}


# ---------------------------------------------------------------- colour helpers
def hsv(h, s=1.0, v=1.0):
    h = (h % 1.0) * 6
    i = int(h)
    f = h - i
    p, q, t = v * (1 - s), v * (1 - s * f), v * (1 - s * (1 - f))
    r, g, b = ((v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q))[i % 6]
    return (int(r * 255), int(g * 255), int(b * 255))


def lerp(a, b, k):
    k = max(0.0, min(1.0, k))
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def scale(c, k):
    k = max(0.0, min(1.0, k))
    return tuple(int(x * k) for x in c)


def rnd(*a):
    """deterministic pseudo random 0..1 for a key / cycle"""
    x = 2166136261
    for v in a:
        x = ((x ^ (int(v) & 0xffffffff)) * 16777619) & 0xffffffff
    x ^= x >> 13
    x = (x * 1274126177) & 0xffffffff
    return (x & 0xffff) / 65535.0


def heat(v):
    """0..1 -> black, red, orange, yellow, white-ish"""
    v = max(0.0, min(1.0, v))
    if v < 0.4:
        return lerp((0, 0, 0), (200, 10, 0), v / 0.4)
    if v < 0.7:
        return lerp((200, 10, 0), (255, 90, 0), (v - 0.4) / 0.3)
    return lerp((255, 90, 0), (255, 200, 40), (v - 0.7) / 0.3)


def level_color(x):
    """0 (good) .. 1 (bad): green, yellow, red"""
    return lerp((60, 255, 0), (255, 200, 0), x * 2) if x < 0.5 else lerp((255, 200, 0), (255, 0, 0), (x - 0.5) * 2)


# ---------------------------------------------------------------- sensors for the live effects
class Sensors:
    """CPU temperature/load and battery level, refreshed at most once a second"""

    def __init__(self, root=""):
        self.root = root or os.environ.get("XMGCC_SYSROOT", "")
        self.t = 0
        self.prev = None
        self.ctx = {"cpu_temp": 45.0, "cpu_load": 0.0, "battery": 100.0}

    def _rd(self, p):
        try:
            with open(self.root + p) as f:
                return f.read().strip()
        except OSError:
            return None

    def get(self):
        now = time.monotonic()
        if now - self.t < 1.0:
            return self.ctx
        self.t = now
        import glob
        for h in glob.glob(self.root + "/sys/class/hwmon/hwmon*"):
            if self._rd(h[len(self.root):] + "/name") == "coretemp":
                v = self._rd(h[len(self.root):] + "/temp1_input")
                if v and v.lstrip("-").isdigit():
                    self.ctx["cpu_temp"] = int(v) / 1000.0
        try:
            with open(self.root + "/proc/stat") as f:
                x = f.readline().split()
            idle, total = int(x[4]) + int(x[5]), sum(int(v) for v in x[1:8])
            if self.prev and total > self.prev[1]:
                self.ctx["cpu_load"] = 100.0 * (1 - (idle - self.prev[0]) / float(total - self.prev[1]))
            self.prev = (idle, total)
        except (OSError, ValueError, IndexError):
            pass
        for b in glob.glob(self.root + "/sys/class/power_supply/BAT*"):
            v = self._rd(b[len(self.root):] + "/capacity")
            if v and v.isdigit():
                self.ctx["battery"] = float(v)
        return self.ctx


# ---------------------------------------------------------------- rendering
def _p(profile):
    name = profile.get("anim", "spectrum")
    p = dict(DEFAULTS.get(name, {}))
    p.update({k: v for k, v in profile.items() if v is not None})
    p["anim"] = name
    p["rgb"] = tuple(p.get("rgb") or (141, 198, 63))
    p["rgb2"] = tuple(p.get("rgb2") or (0, 0, 0))
    p["s"] = 0.25 + 0.2 * max(1, min(10, int(p.get("speed", 5))))       # 0.45 .. 2.25
    return p


def _axis(r, c, direction):
    return {"right": c / float(COLS), "left": -c / float(COLS),
            "up": r / float(ROWS), "down": -r / float(ROWS)}.get(direction, c / float(COLS))


PER_KEY_RANDOM = ("starlight", "rings", "spectrum", "rainbow_wave")   # random = every key its own colour
HUE_SHIFT = ("fire", "aurora_flow")                                   # random = the whole look drifts in hue


def hue_shift(c, dh):
    h, sat, v = colorsys.rgb_to_hsv(c[0] / 255.0, c[1] / 255.0, c[2] / 255.0)
    return hsv(h + dh, sat, v)


def render(profile, t, ctx=None):
    p = _p(profile)
    ctx = ctx or {"cpu_temp": 45.0, "cpu_load": 20.0, "battery": 80.0}
    name, s, A, B = p["anim"], p["s"], p["rgb"], p["rgb2"]
    rand = bool(p.get("random"))
    drift = (t * (0.012 + 0.012 * s)) % 1.0        # one trip round the colour wheel in ~25-60 s
    if rand and name not in PER_KEY_RANDOM + HUE_SHIFT:
        # the two colours drift through the spectrum, opposite each other; B keeps its brightness
        A = hsv(drift)
        vb = max(B) / 255.0
        B = hsv(drift + 0.5, 1.0, vb) if vb > 0.02 else B
    out = {}
    for r in range(ROWS):
        for c in range(COLS):
            col = _key(name, p, s, A, B, r, c, t, ctx)
            if rand and name in HUE_SHIFT:
                col = hue_shift(col, drift)
            out[(r, c)] = col
    return out


def _key(name, p, s, A, B, r, c, t, ctx):
    if name == "spectrum":
        return hsv(t * s * 0.08 + (rnd(r, c, 9) if p.get("random") else 0))
    if name == "rainbow_wave":
        return hsv(_axis(r, c, p.get("direction")) * 0.9 - t * s * 0.25 + (rnd(r, c, 9) * 0.35 if p.get("random") else 0))
    if name == "color_wave":
        x = _axis(r, c, p.get("direction")) * 2 * math.pi
        return lerp(A, B, (math.sin(x - t * s * 2.2) + 1) / 2)
    if name == "color_shift":
        return lerp(A, B, (math.sin(t * s * 0.9) + 1) / 2)
    if name == "starlight":
        freq = 0.35 + rnd(r, c, 1) * 0.65
        ph = t * s * freq * 1.6 + rnd(r, c, 2) * 40
        v = max(0.0, math.sin(ph)) ** 6
        col = hsv(rnd(r, c, int(ph / (2 * math.pi)))) if p.get("random") else A
        return lerp(B, col, v)
    if name == "matrix":
        k = ROWS - 1 - r                                  # 0 = top row
        sp = 0.6 + rnd(c, 7) * 0.9
        y = (t * s * sp * 2.2 + rnd(c, 3) * 20) % (ROWS + 5)
        d = y - k
        if 0 <= d < 1:
            return lerp(A, (230, 255, 230), 0.6)          # bright head
        if 1 <= d < 4.5:
            return lerp(B, A, 1 - (d - 1) / 3.5)
        return B
    if name == "fire":
        base = 1.0 - r / (ROWS - 0.3)
        fl = (math.sin(t * s * 6.0 + c * 1.7 + r * 2.3) * math.sin(t * s * 3.7 + c * 0.9 - r)
              + math.sin(t * s * 9.1 + c * 2.9) * 0.4)
        return heat(base * 0.85 + fl * 0.22 + 0.08)
    if name == "ocean":
        v = (math.sin(c * 0.45 + t * s) + math.sin(r * 0.8 - t * s * 0.7) + math.sin((c + r) * 0.3 + t * s * 1.3)) / 3
        col = lerp(B, A, (v + 1) / 2)
        return scale(col, 0.55 + 0.45 * (v + 1) / 2)
    if name == "aurora_flow":
        v = math.sin(c * 0.35 + t * s * 0.6 + math.sin(r * 0.9 + t * s * 0.4) * 1.5)
        hue = 0.33 + 0.25 * (math.sin(t * s * 0.15 + c * 0.08) + 1) / 2   # green .. blue .. violet
        return hsv(hue, 0.85, 0.15 + 0.85 * (v + 1) / 2)
    if name == "scanner":
        x = (math.sin(t * s * 1.4) + 1) / 2 * (COLS - 1)
        v = max(0.0, 1 - abs(c - x) / 2.8) ** 1.6
        return lerp(B, A, v)
    if name == "rings":
        d = math.hypot((r - 2.5) * 1.6, c - 7.5)
        ph = (d - t * s * 3.5) % 7.0
        v = max(0.0, 1 - abs(ph - 0.6) / 1.1)
        col = hsv(d * 0.06 - t * s * 0.05) if p.get("random") else A
        return lerp(B, col, v)
    if name == "heartbeat":
        per = 1.6 / s
        ph = (t % per) / per
        v = math.exp(-((ph - 0.05) / 0.045) ** 2) + 0.75 * math.exp(-((ph - 0.24) / 0.045) ** 2)
        return lerp(B, A, min(1.0, v))
    if name == "police":
        per = 1.2 / s
        ph = (t % per) / per
        left = c < COLS // 2
        on = (ph < 0.5) == left
        strobe = 1.0 if (int(ph * 8) % 2 == 0) else 0.25
        return scale(A if left else B, strobe if on else 0.04)
    if name == "cpu_temp":
        x = (ctx.get("cpu_temp", 45) - 45) / 45.0         # 45 C .. 90 C
        return A if x <= 0 else level_color(min(1.0, x))
    if name == "cpu_load":
        if r >= 4:
            fill = ctx.get("cpu_load", 0) / 100.0 * COLS
            if c < fill:
                return scale(level_color(c / float(COLS - 1)), 1.0 if c < int(fill) else (fill - int(fill)) + 0.15)
            return B
        return scale(A, 0.5)
    if name == "battery":
        if r == ROWS - 1:
            lvl = ctx.get("battery", 100) / 100.0
            fill = lvl * COLS
            if c < fill:
                return level_color(1 - lvl) if lvl < 0.5 else A
            return B
        return scale(A, 0.45)
    return (0, 0, 0)


# ---------------------------------------------------------------- static designs (presets)
def gradient(a, b, direction="right"):
    keys = {}
    for r in range(ROWS):
        for c in range(COLS):
            k = {"right": c / (COLS - 1.0), "left": 1 - c / (COLS - 1.0),
                 "up": r / (ROWS - 1.0), "down": 1 - r / (ROWS - 1.0),
                 "diagonal": (c / (COLS - 1.0) + r / (ROWS - 1.0)) / 2}[direction]
            keys["%d,%d" % (r, c)] = list(lerp(a, b, k))
    return keys


def random_palette(seed=1):
    rng = random.Random(seed)
    return {"%d,%d" % (r, c): list(hsv(rng.random(), 0.9, 1)) for r in range(ROWS) for c in range(COLS)}

