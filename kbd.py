# SPDX-License-Identifier: MIT
# XMG Control Center - keyboard lighting.
# The LAPQC71 (XMG Fusion/Neo 15 2019) keyboard is lit by an ITE 8291 rev 0.03 USB controller
# (048d:ce00). It is driven from user space through the vendored ite8291r3_ctl library (GPL-2.0,
# github.com/pobrn/ite8291r3-ctl). The package's udev rule gives the logged-in user access
# (uaccess), the root daemon restores the saved profile at boot and after resume.
import errno
import logging
import os
import subprocess
import sys
import threading
import time

sys.path.insert(0, os.path.join(os.environ.get("XMGCC_LIB", "/usr/lib/xmg-control-center"), "vendor"))
try:
    from ite8291r3_ctl import ite8291r3 as ite
    import usb.core
    import usb.util
except Exception:                       # pyusb or the vendored copy missing
    ite = None

log = logging.getLogger("xmgcc.kbd")
_lock = threading.Lock()                # one keyboard operation at a time in this process
RETRIES = 6                             # EBUSY: another process (the boot service) may be mid-write
TRAFFIC = None                          # set by the app: log every USB packet (detailed log)

EFFECTS = {
    # name: properties the controller accepts for it
    "breathing": ("speed", "color"),
    "wave":      ("speed", "direction"),
    "random":    ("speed", "color", "reactive"),
    "rainbow":   (),
    "ripple":    ("speed", "color", "reactive"),
    "marquee":   ("speed",),
    "raindrop":  ("speed", "color"),
    "aurora":    ("speed", "color", "reactive"),
    "fireworks": ("speed", "color", "reactive"),
}
DIRECTIONS = ("right", "left", "up", "down")
ROWS, COLS = 6, 16          # positions that exist on the LAPQC71 keyboard (row 0 = bottom)

# Approximate labels for the 16 x 6 matrix (row 0 is the bottom row). WASD and the arrow keys
# are confirmed by the upstream "gaming mode" animation; use "Find key" to check the rest.
LAYOUT = [
    ["Ctrl", "Fn", "Super", "Alt", "Space", "Space", "Space", "Space", "Space", "Space", "AltGr", "Menu", "Ctrl", "←", "↓", "→"],
    ["Shift", "\\", "Z", "X", "C", "V", "B", "N", "M", ",", ".", "/", "Shift", "Shift", "↑", "End"],
    ["Caps", "Caps", "A", "S", "D", "F", "G", "H", "J", "K", "L", ";", "'", "Enter", "Enter", "PgDn"],
    ["Tab", "Tab", "Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P", "[", "]", "#", "PgUp"],
    ["`", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "-", "=", "Bksp", "Bksp", "Home"],
    ["Esc", "F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10", "F11", "F12", "Prt", "Ins", "Del"],
]

try:
    import anim
except ImportError:                     # running from another directory
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import anim


def keys_at(*labels):
    """matrix positions ("r,c") of keys by their (approximate) label"""
    want = set(labels)
    return ["%d,%d" % (r, c) for r in range(ROWS) for c in range(COLS) if LAYOUT[r][c] in want]


def design(base, groups, brightness=40):
    """per-key preset: background colour plus [(colour, [labels])]"""
    keys = {}
    for rgb, labels in groups:
        for k in keys_at(*labels):
            keys[k] = list(rgb)
    return {"mode": "perkey", "brightness": brightness, "base": list(base), "keys": keys}


def mono(rgb, b=30):
    return {"mode": "mono", "rgb": list(rgb), "brightness": b}


def grad(a, b, direction="right", brightness=35):
    return {"mode": "perkey", "brightness": brightness, "base": [0, 0, 0],
            "keys": anim.gradient(a, b, direction)}


def hw(effect, b=30, **kw):
    return dict({"mode": "effect", "effect": effect, "brightness": b}, **kw)


def ani(name, b=35, **kw):
    d = dict(anim.DEFAULTS.get(name, {}))
    d.update(kw)
    return dict({"mode": "anim", "anim": name, "brightness": b}, **d)


GREEN = (141, 198, 63)
LETTERS = list("QWERTYUIOPASDFGHJKLZXCVBNM")
MODS = ["Ctrl", "Fn", "Super", "Alt", "AltGr", "Menu", "Shift", "Tab", "Caps", "Enter", "Bksp", "Esc"]
FROW = ["F%d" % i for i in range(1, 13)]
ARROWS = ["←", "↓", "→", "↑"]

PRESET_GROUPS = [
    ("Colours", {
        "XMG green": mono(GREEN), "Lime": mono((90, 255, 0)), "Ice blue": mono((110, 200, 255)),
        "Deep blue": mono((0, 40, 255)), "Cyan": mono((0, 255, 220)), "Violet": mono((140, 50, 255)),
        "Hot pink": mono((255, 30, 150)), "Crimson": mono((230, 10, 40)), "Amber": mono((255, 140, 0)),
        "Gold": mono((255, 190, 20)), "Warm white": mono((255, 190, 110), 25), "Cool white": mono((220, 235, 255), 25),
        "Night (dim amber)": mono((255, 110, 10), 6),
    }),
    ("Designs", {
        "Gaming WASD": design((10, 40, 10), [((141, 255, 40), ["W", "A", "S", "D"] + ARROWS)]),
        "FPS": design((6, 18, 6), [((255, 30, 0), ["W", "A", "S", "D"]),
                                   ((255, 160, 0), ["Shift", "Ctrl", "Space", "R", "E", "Q", "F", "G"]),
                                   ((0, 160, 255), ["1", "2", "3", "4", "5"])]),
        "MOBA": design((10, 6, 20), [((0, 220, 255), ["Q", "W", "E", "R"]), ((255, 200, 0), ["D", "F"]),
                                     ((160, 60, 255), ["1", "2", "3", "4", "5", "6"]), ((255, 40, 40), ["B", "Tab"])]),
        "Racing": design((15, 4, 0), [((255, 60, 0), ARROWS + ["W", "A", "S", "D"]),
                                      ((255, 255, 255), ["Space", "Shift", "Ctrl"])]),
        "Coding": design((40, 40, 40), [((0, 200, 255), ["[", "]", ";", "'", ",", ".", "/", "\\", "-", "=", "`", "#"]),
                                        ((160, 60, 255), FROW), ((255, 140, 0), MODS)], 30),
        "XMG two-tone": design((255, 255, 255), [(GREEN, LETTERS + [str(i) for i in range(10)])], 30),
        "Stealth": design((0, 0, 0), [((30, 90, 20), ["W", "A", "S", "D"] + ARROWS)], 20),
        "Sunset": grad((255, 120, 0), (200, 0, 160)),
        "Ocean gradient": grad((0, 20, 160), (0, 255, 220), "up"),
        "Cyberpunk": grad((255, 0, 140), (0, 230, 255)),
        "Forest": grad((0, 120, 20), (200, 255, 0), "up"),
        "Fire and ice": grad((255, 30, 0), (0, 120, 255)),
        "Toxic": grad((141, 198, 63), (0, 60, 0), "diagonal"),
        "Candy": grad((255, 80, 200), (120, 220, 255), "diagonal"),
        "Confetti": {"mode": "perkey", "brightness": 35, "base": [0, 0, 0], "keys": anim.random_palette(7)},
    }),
    ("Hardware effects", {
        "Wave": hw("wave", speed=6, direction="right"), "Wave up": hw("wave", speed=6, direction="up"),
        "Rainbow": hw("rainbow"), "Breathing green": hw("breathing", speed=4, rgb=list(GREEN)),
        "Breathing colours": hw("breathing", speed=4),
        "Reactive ripple": hw("ripple", 35, speed=7, rgb=list(GREEN), reactive=True),
        "Reactive fireworks": hw("fireworks", 35, speed=7, reactive=True),
        "Reactive keys": hw("random", 35, speed=6, rgb=list(GREEN), reactive=True),
        "Aurora": hw("aurora", speed=5), "Raindrop": hw("raindrop", speed=5),
        "Marquee": hw("marquee", speed=6), "Random keys": hw("random", speed=5),
    }),
    ("Animated (service)", {anim.EFFECTS[n][0]: ani(n) for n in anim.EFFECTS}),
    ("Other", {"Off": {"mode": "off"}}),
]
PRESETS = {n: p for _, grp in PRESET_GROUPS for n, p in grp.items()}


class KbdError(Exception):
    pass


def available():
    """(ok, reason)"""
    if ite is None:
        return False, "python-pyusb or the bundled ite8291r3-ctl is missing"
    try:
        devs = list(ite.get_all() or [])
    except Exception as e:
        return False, "USB access failed: %s" % e
    if not devs:
        return False, "no ITE 8291 keyboard controller found (lsusb -d 048d:)"
    return True, ""


def _busy(e):
    return getattr(e, "errno", None) == errno.EBUSY or "Resource busy" in str(e)


def holders(dev=None):
    """which processes have the controller's USB device node open (fuser, psmisc)"""
    try:
        dev = dev or usb.core.find(idVendor=ite.VENDOR_ID, custom_match=lambda d: d.idProduct in ite.PRODUCT_IDS)
        node = "/dev/bus/usb/%03d/%03d" % (dev.bus, dev.address)
    except Exception:
        return ""
    try:
        p = subprocess.run(["fuser", "-v", node], capture_output=True, text=True, timeout=5)
        lines = [ln.strip() for ln in (p.stdout + p.stderr).splitlines()[1:] if ln.strip()]
        me = str(os.getpid())
        lines = [ln for ln in lines if (" %s " % me) not in (" %s " % ln)]
        return "; ".join(lines)
    except Exception:
        return ""


def _hw_driver():
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import hw
        return hw.ite_kernel_driver()
    except Exception:
        return None


def _release(h):
    """give the interface and the device node back (the next open would get EBUSY otherwise)"""
    try:
        usb.util.release_interface(h.usb_dev, 1)
    except Exception:
        pass
    try:
        usb.util.dispose_resources(h.usb_dev)
    except Exception:
        pass


def _open_claimed():
    """open + claim the controller, retrying while it is busy; raises KbdError"""
    if ite is None:
        raise KbdError("python-pyusb or the bundled ite8291r3-ctl is missing")
    last = None
    for attempt in range(RETRIES):
        h = None
        try:
            h = ite.get(None, TRAFFIC)
            usb.util.claim_interface(h.usb_dev, 1)
            return h
        except FileNotFoundError:
            raise KbdError("no ITE 8291 keyboard controller found")
        except Exception as e:      # usb.core.USBError and friends
            last = e
            if h is not None:
                _release(h)
            if not _busy(e) or attempt == RETRIES - 1:
                break
            log.warning("keyboard busy (attempt %d/%d), retrying", attempt + 1, RETRIES)
            time.sleep(0.25 * (attempt + 1))
    raise KbdError(_explain(last))


def _explain(e):
    msg = str(e)
    if _busy(e):
        who = holders()
        kd = _hw_driver()
        if kd and kd not in ("hid-generic", "usbhid", "none"):
            who = ("kernel driver %s owns it - remove the package that provides it, e.g. "
                   "tuxedo-drivers" % kd) + ("; " + who if who else "")
        msg = ("the keyboard controller is in use by another program%s. Close it (OpenRGB, "
               "ite8291r3-ctl, a TUXEDO or other control center) and try again"
               % ((" (" + who + ")") if who else ""))
    elif "Access denied" in msg or "Errno 13" in msg:
        msg += " - log out and in once after installing (the udev rule gives your user access)"
    log.error("keyboard: %s", msg)
    return msg


def _run(fn):
    """open the controller, run fn(handle), always release it. A busy device in the middle of
    the operation retries the whole operation (all writes are idempotent)."""
    with _lock:
        for attempt in range(RETRIES):
            h = _open_claimed()
            try:
                return fn(h)
            except KbdError:
                raise
            except Exception as e:
                if not _busy(e) or attempt == RETRIES - 1:
                    raise KbdError(_explain(e))
                time.sleep(0.25 * (attempt + 1))
            finally:
                _release(h)


class Session:
    """keeps the controller open for streaming animation frames (used by the xmg-ccd service)"""

    def __init__(self, brightness=35):
        self.h = _open_claimed()
        try:
            self.h.enable_user_mode(_clamp_b(brightness), False)
        except Exception as e:
            self.close()
            raise KbdError(_explain(e))

    def frame(self, cmap):
        try:
            self.h.set_key_colors(cmap, enable_user_mode=False)
        except Exception as e:
            raise KbdError(str(e))

    def close(self):
        if self.h is not None:
            _release(self.h)
            self.h = None


def _speed(ui):
    """UI speed 1 (slow) .. 10 (fast) -> controller 10 (slowest) .. 0 (fastest)"""
    return max(0, min(10, 10 - int(ui)))


def _clamp_b(b):
    return max(0, min(50, int(b)))


def apply(profile, save=True):
    """apply a profile dict; save=True asks the controller to keep it (survives reboots)"""
    mode = profile.get("mode", "mono")
    log.info("keyboard apply (save=%s): %s", save, profile)
    try:
        _run(lambda h: _apply(h, profile, mode, save))
    except KbdError:
        raise
    except Exception as e:
        log.exception("keyboard apply failed")
        raise KbdError(str(e))


def _apply(h, profile, mode, save):
    if mode == "anim":         # a still frame (the service streams the real animation)
        h.set_key_colors(anim.render(profile, 0.0), brightness=_clamp_b(profile.get("brightness", 35)), save=False)
        return
    if mode == "off":
        h.turn_off()
        return
    b = _clamp_b(profile.get("brightness", 25))
    if mode == "mono":
        h.set_color(tuple(int(x) for x in profile.get("rgb", (255, 255, 255))), brightness=b, save=save)
    elif mode == "perkey":
        base = tuple(int(x) for x in profile.get("base", (0, 0, 0)))
        cmap = {(r, c): base for r in range(ROWS) for c in range(COLS)}
        for k, rgb in (profile.get("keys") or {}).items():
            r, c = (int(x) for x in k.split(","))
            if 0 <= r < ROWS and 0 <= c < COLS:
                cmap[(r, c)] = tuple(int(x) for x in rgb)
        h.set_key_colors(cmap, brightness=b, save=save)
    elif mode == "effect":
        name = profile.get("effect", "wave")
        if name not in EFFECTS:
            raise KbdError("unknown effect " + name)
        props = EFFECTS[name]
        kw = {"brightness": b, "save": 1 if save else 0}
        if "speed" in props:
            kw["speed"] = _speed(profile.get("speed", 5))
        if "direction" in props:
            kw["direction"] = ite.directions.get(profile.get("direction", "right"), 1)
        if "reactive" in props and profile.get("reactive"):
            kw["reactive"] = 1
        if "color" in props:
            rgb = profile.get("rgb")
            if rgb:     # custom colour: palette slot 1 holds it
                h.set_palette_color(1, tuple(int(x) for x in rgb))
                kw["color"] = 1
            else:       # multicolour: the default palette, all colours
                h.restore_default_palette()
                kw["color"] = ite.colors["random"]
        h.set_effect(ite.effects[name](**kw))
    else:
        raise KbdError("unknown mode " + mode)


def set_brightness(b):
    _run(lambda h: h.set_brightness(_clamp_b(b)))


def find_key(row, col, brightness=40):
    """light one matrix position in white, everything else dark"""
    log.info("find key row %d col %d", row, col)
    _run(lambda h: h.set_key_colors({(row, col): (255, 255, 255)}, brightness=_clamp_b(brightness), save=False))


def state():
    try:
        return _run(lambda h: {"fw": ".".join(str(x) for x in h.get_fw_version()),
                               "brightness": h.get_brightness(), "off": h.is_off()})
    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":      # used by the root daemon: python3 kbd.py '<json profile>'
    import json
    try:
        apply(json.loads(sys.argv[1]), save=True)
    except (KbdError, IndexError, ValueError) as e:
        print("keyboard:", e, file=sys.stderr)
        sys.exit(1)

