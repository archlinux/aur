# SPDX-License-Identifier: MIT
# XMG Control Center - root-side actions (used by the pkexec helper and the daemon).
# Every setter validates its input, applies it and records it in /etc/xmg-control-center/settings.json
# so the daemon can restore it at boot, after resume and on AC/battery changes.
import json
import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hw  # noqa: E402

LIGHTBAR = "/sys/class/leds/qc71_laptop::lightbar"


class Err(Exception):
    pass


def save_settings(s):
    os.makedirs(hw.P(hw.CONF_DIR), exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=hw.P(hw.CONF_DIR), prefix=".settings.")
    with os.fdopen(fd, "w") as f:
        json.dump(s, f, indent=2, sort_keys=True)
    os.chmod(tmp, 0o644)
    os.replace(tmp, hw.P(hw.SETTINGS))


def update(**kw):
    s = hw.load_settings()
    for k, v in kw.items():
        if isinstance(s.get(k), dict) and isinstance(v, dict):
            s[k].update(v)
        else:
            s[k] = v
    save_settings(s)
    return s


def _w(path, value):
    e = hw.wr(path, value)
    if e:
        raise Err(e)


# ------------------------------------------------------------------ CPU
def set_governor(gov, persist=True):
    st = hw.cpu_state()
    if gov not in st["governors"]:
        raise Err("governor %r not offered by %s (available: %s)" % (gov, st["driver"], " ".join(st["governors"])))
    errs = [hw.wr(p, gov) for p in hw.g(hw.CPU + "/cpu[0-9]*/cpufreq/scaling_governor")]
    errs = [e for e in errs if e]
    if errs:
        raise Err(errs[0])


def set_epp(epp):
    st = hw.cpu_state()
    if not st["epps"]:
        raise Err("this CPU driver has no energy/performance preference")
    if epp not in st["epps"]:
        raise Err("EPP %r not available (%s)" % (epp, " ".join(st["epps"])))
    if st["governor"] == "performance" and epp != "performance":
        raise Err("the performance governor fixes EPP to 'performance' - pick 'powersave' first")
    for p in hw.g(hw.CPU + "/cpu[0-9]*/cpufreq/energy_performance_preference"):
        _w(p, epp)


def set_turbo(on):
    if hw.exists(hw.PSTATE + "/no_turbo"):
        _w(hw.PSTATE + "/no_turbo", "0" if on else "1")
    elif hw.exists(hw.CPU + "/cpufreq/boost"):
        _w(hw.CPU + "/cpufreq/boost", "1" if on else "0")
    else:
        raise Err("no turbo switch found")


def set_perf(lo, hi):
    lo, hi = int(lo), int(hi)
    if not (0 <= lo <= hi <= 100 and hi >= 20):
        raise Err("performance range must be 0 <= min <= max <= 100, max >= 20")
    if not hw.exists(hw.PSTATE + "/max_perf_pct"):
        raise Err("intel_pstate limits not available")
    # order matters: the kernel refuses min > max
    _w(hw.PSTATE + "/max_perf_pct", hi)
    _w(hw.PSTATE + "/min_perf_pct", lo)


def set_ppd(name):
    cur, avail = hw.ppd_profiles()
    if not avail:
        return "power-profiles-daemon not running"
    if name not in avail:
        name = "balanced" if "balanced" in avail else avail[0]
    rc, out = hw.run(["powerprofilesctl", "set", name], timeout=10)
    return None if rc == 0 else out.strip()


# ------------------------------------------------------------------ fans (qc71_laptop)
def _pwm_dev():
    h = hw.hwmon_by_name("qc71_laptop.hwmon.pwm")
    if not h:
        raise Err("fan control needs the qc71_laptop driver (fan boost support from the EC)")
    return h


def fan_mode(mode):
    """auto | boost (full speed) | curve (the daemon drives pwm1/pwm2)"""
    if mode not in ("auto", "boost", "curve"):
        raise Err("fan mode must be auto, boost or curve")
    h = _pwm_dev()
    if mode == "auto":
        _w(h + "/pwm1_enable", 2)
    elif mode == "boost":
        _w(h + "/pwm1_enable", 0)
    # curve: the daemon switches to manual (1) and writes pwm values itself


def fan_flag(name, on):
    attr = {"reduced_duty": "fan_reduced_duty_cycle", "always_on": "fan_always_on"}[name]
    p = hw.QC71 + "/" + attr
    if not hw.exists(p):
        raise Err("%s not supported (needs qc71_laptop and BIOS 0114 or newer)" % attr)
    _w(p, 1 if on else 0)


def validate_curve(curve):
    if not isinstance(curve, list) or not 2 <= len(curve) <= 10:
        raise Err("a fan curve needs 2 to 10 points")
    pts = []
    for p in curve:
        t, d = int(p[0]), int(p[1])
        if not (20 <= t <= 100 and 0 <= d <= 100):
            raise Err("curve points: 20-100 °C, 0-100 %")
        pts.append([t, d])
    pts.sort()
    for a, b in zip(pts, pts[1:]):
        if b[1] < a[1]:
            raise Err("the curve must not go down as the temperature rises")
    if pts[-1][0] > 92 or pts[-1][1] < 100:
        pts.append([92, 100])       # safety: full speed from 92 °C, always
    return pts


# ------------------------------------------------------------------ battery / keyboard keys
def charge_limit(n):
    n = int(n)
    if not 40 <= n <= 100:
        raise Err("charge limit must be 40-100 %")
    bat = hw.battery()
    if not bat or bat["limit"] is None:
        raise Err("charge limit needs the qc71_laptop driver (BIOS 0114 or newer)")
    _w(bat["path"] + "/charge_control_end_threshold", n)


def qc71_flag(attr, on):
    if attr not in ("fn_lock", "fn_lock_switch", "super_key_lock"):
        raise Err("unknown setting " + attr)
    p = hw.QC71 + "/" + attr
    if not hw.exists(p):
        raise Err(attr + " not supported on this BIOS / driver")
    _w(p, 1 if on else 0)


def lightbar(on=None, color=None, rainbow=None, s3=None):
    if not hw.exists(LIGHTBAR):
        raise Err("no lightbar")
    if color is not None:
        if not re.fullmatch(r"[0-9]{3}", str(color)):
            raise Err("lightbar colour is three digits 0-9 (r g b)")
        _w(LIGHTBAR + "/color", color)
    if rainbow is not None:
        _w(LIGHTBAR + "/rainbow_mode", 1 if rainbow else 0)
    if on is not None:
        _w(LIGHTBAR + "/brightness", 1 if on else 0)
    if s3 is not None:
        _w(LIGHTBAR + "/brightness_s3", 1 if s3 else 0)


# ------------------------------------------------------------------ camera / wifi
def camera(enabled):
    cams = hw.cameras()
    if not cams:
        raise Err("no USB camera found")
    for c in cams:
        _w(c["path"] + "/authorized", 1 if enabled else 0)


def touchpad(enabled):
    pads = hw.touchpads()
    if not pads:
        raise Err("no touchpad found")
    for t in pads:
        _w(t["path"] + "/inhibited", 0 if enabled else 1)


def wifi_powersave(on):
    ifs = [x.rsplit("/", 2)[1] for x in hw.g("/sys/class/net/*/wireless")]
    if not ifs:
        raise Err("no wireless interface")
    if not hw.have("iw"):
        raise Err("the iw package is needed")
    for i in ifs:
        rc, out = hw.run(["iw", "dev", i, "set", "power_save", "on" if on else "off"])
        if rc:
            raise Err(out.strip())


# ------------------------------------------------------------------ Linux integration
def set_aspm(policy):
    st = hw.aspm()
    if policy not in st["choices"]:
        raise Err("ASPM policy must be one of: " + " ".join(st["choices"]))
    try:
        with open(hw.P(hw.ASPM_POLICY), "w") as f:
            f.write(policy)
    except PermissionError:
        raise Err("the BIOS keeps control of PCIe power saving (Native ASPM is disabled in the BIOS)")
    except OSError as e:
        if e.errno == 1:
            raise Err("the BIOS keeps control of PCIe power saving (Native ASPM is disabled in the BIOS)")
        raise Err(str(e))


NV_RULES = """# XMG Control Center: runtime power management for the NVIDIA GPU (all its PCI functions),
# from the NVIDIA driver README (PCI-Express Runtime D3 Power Management)
ACTION=="bind", SUBSYSTEM=="pci", ATTR{vendor}=="0x10de", ATTR{class}=="0x030000", TEST=="power/control", ATTR{power/control}="auto"
ACTION=="bind", SUBSYSTEM=="pci", ATTR{vendor}=="0x10de", ATTR{class}=="0x030200", TEST=="power/control", ATTR{power/control}="auto"
ACTION=="unbind", SUBSYSTEM=="pci", ATTR{vendor}=="0x10de", ATTR{class}=="0x030000", TEST=="power/control", ATTR{power/control}="on"
ACTION=="unbind", SUBSYSTEM=="pci", ATTR{vendor}=="0x10de", ATTR{class}=="0x030200", TEST=="power/control", ATTR{power/control}="on"
# the GPU's HDMI audio, USB-C and UCSI functions must sleep too, or they keep the GPU awake
ACTION=="add", SUBSYSTEM=="pci", ATTR{vendor}=="0x10de", ATTR{class}=="0x040300", TEST=="power/control", ATTR{power/control}="auto"
ACTION=="add", SUBSYSTEM=="pci", ATTR{vendor}=="0x10de", ATTR{class}=="0x0c0330", TEST=="power/control", ATTR{power/control}="auto"
ACTION=="add", SUBSYSTEM=="pci", ATTR{vendor}=="0x10de", ATTR{class}=="0x0c8000", TEST=="power/control", ATTR{power/control}="auto"
"""
NV_OPTS = """# XMG Control Center: let the NVIDIA driver power the Turing GPU off when it is idle
# (fine-grained runtime D3; the driver enables it by itself only for Ampere and newer)
options nvidia NVreg_DynamicPowerManagement=0x02
"""


def _write(path, text):
    os.makedirs(os.path.dirname(hw.P(path)), exist_ok=True)
    with open(hw.P(path), "w") as f:
        f.write(text)
    os.chmod(hw.P(path), 0o644)


def nvidia_rtd3(on):
    """returns notes; needs a restart (the module option is read when the driver loads)"""
    notes = []
    if on:
        _write(hw.NV_MODPROBE, NV_OPTS)
        _write(hw.NV_UDEV, NV_RULES)
    else:
        for p in (hw.NV_MODPROBE, hw.NV_UDEV):
            try:
                os.unlink(hw.P(p))
            except FileNotFoundError:
                pass
    hw.run(["udevadm", "control", "--reload"], timeout=30)
    # the nvidia module may be loaded from the initramfs: rebuild it so it sees the option
    if hw.have("mkinitcpio"):
        rc, out = hw.run(["mkinitcpio", "-P"], timeout=900)
        notes.append("initramfs rebuilt" if rc == 0 else "mkinitcpio failed: " + out.strip().splitlines()[-1])
    elif hw.have("dracut"):
        rc, out = hw.run(["dracut", "--regenerate-all", "--force"], timeout=900)
        notes.append("initramfs rebuilt" if rc == 0 else "dracut failed")
    notes.append("restart to apply")
    return notes


# ------------------------------------------------------------------ profiles
def profile_values(name, s=None):
    s = s or hw.load_settings()
    if name == "custom":
        return dict(s["custom"])
    if name not in hw.PROFILES:
        raise Err("unknown profile " + name)
    return dict(hw.PROFILES[name])


def apply_profile(name, s=None):
    """returns a list of non-fatal problems"""
    s = s or hw.load_settings()
    v = profile_values(name, s)
    problems = []

    def tryit(fn, *a):
        try:
            r = fn(*a)
            if isinstance(r, str):
                problems.append(r)
        except Err as e:
            problems.append(str(e))
    tryit(set_ppd, v.get("ppd", "balanced"))          # first: ppd rewrites EPP itself
    tryit(set_governor, v.get("governor", "powersave"))
    if v.get("governor") != "performance" and v.get("epp"):
        tryit(set_epp, v["epp"])
    tryit(set_turbo, bool(v.get("turbo", True)))
    tryit(set_perf, v.get("min_perf", 0), v.get("max_perf", 100))
    if hw.qc71_loaded():
        # a profile only takes the fans over when it asks for full speed (overboost);
        # otherwise the fan mode chosen on the Fans page stays
        tryit(fan_mode, "boost" if v.get("fan") == "boost" else s["fan"].get("mode", "auto"))
        if "reduced_duty" in v:
            tryit(fan_flag, "reduced_duty", bool(v["reduced_duty"]))
    return problems


def restore(s=None, with_profile=True):
    """re-apply everything saved (boot, resume)"""
    s = s or hw.load_settings()
    problems = []

    def tryit(fn, *a, **kw):
        try:
            fn(*a, **kw)
        except Err as e:
            problems.append(str(e))
        except Exception as e:      # noqa: BLE001 - never let restore die halfway
            problems.append("%s: %s" % (fn.__name__, e))
    if with_profile:
        prof = s["profile"]
        if s["auto_profile"].get("enabled"):
            prof = s["auto_profile"]["ac" if hw.on_ac() else "battery"]
        problems += apply_profile(prof, s)
    if hw.qc71_loaded():
        if not with_profile:
            tryit(fan_mode, s["fan"].get("mode", "auto"))
        tryit(fan_flag, "always_on", bool(s["fan"].get("always_on")))
        if s.get("charge_limit"):
            tryit(charge_limit, s["charge_limit"])
        for a in ("fn_lock", "super_key_lock"):
            if s.get(a) is not None:
                tryit(qc71_flag, a, s[a])
        if s.get("lightbar"):
            lb = s["lightbar"]
            tryit(lightbar, lb.get("on"), lb.get("color"), lb.get("rainbow"), lb.get("s3"))
    if s.get("camera_enabled") is False:
        tryit(camera, False)
    if s.get("touchpad_enabled") is False:
        tryit(touchpad, False)
    if s.get("wifi_powersave") is not None:
        tryit(wifi_powersave, s["wifi_powersave"])
    if s.get("aspm_policy") and hw.aspm()["os_control"]:
        tryit(set_aspm, s["aspm_policy"])
    # the keyboard is owned by the xmg-ccd service (it streams animations): it re-applies itself
    return problems


KBD_RUN = "/run/xmg-control-center/keyboard.json"     # profile shown now but not kept


def service_pid():
    rc, out = hw.run(["systemctl", "show", "-p", "MainPID", "--value", "xmg-ccd.service"], timeout=10)
    try:
        return int(out.strip() or 0) if rc == 0 else 0
    except ValueError:
        return 0


def signal_service(sig):
    """tell xmg-ccd that the keyboard profile changed (SIGUSR1) or must be re-applied (SIGUSR2)"""
    import signal as _s
    pid = service_pid()
    if pid > 0:
        try:
            os.kill(pid, getattr(_s, sig))
            return True
        except OSError:
            pass
    return False


def load_module():
    rc, out = hw.run(["modprobe", "qc71_laptop"], timeout=30)
    if rc:
        raise Err(out.strip() or "modprobe qc71_laptop failed")


def restart_daemon():
    subprocess.run(["systemctl", "try-restart", "xmg-ccd.service"], capture_output=True, timeout=20)

