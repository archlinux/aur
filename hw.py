# SPDX-License-Identifier: MIT
# XMG Control Center - hardware access shared by the app (user), the helper and the daemon (root).
# Everything here reads sysfs/procfs; writes are done by the root helper/daemon only.
# XMGCC_SYSROOT=/some/dir prefixes every path (used for testing with a fake sysfs tree).
import glob
import json
import os
import re
import shutil
import subprocess

SYSROOT = os.environ.get("XMGCC_SYSROOT", "")
LIB = "/usr/lib/xmg-control-center"
CONF_DIR = "/etc/xmg-control-center"
SETTINGS = CONF_DIR + "/settings.json"

QC71 = "/sys/devices/platform/qc71_laptop"
CPU = "/sys/devices/system/cpu"
PSTATE = CPU + "/intel_pstate"
ITE_VENDOR = "048d"
ITE_PRODUCTS = ("6004", "6006", "600b", "ce00")
NV_PCI = "/sys/bus/pci/devices/0000:01:00.0"


def P(path):
    return SYSROOT + path


def rd(path, default=None):
    try:
        with open(P(path)) as f:
            return f.read().strip()
    except OSError:
        return default


def rd_int(path, default=None):
    v = rd(path)
    try:
        return int(v)
    except (TypeError, ValueError):
        return default


def wr(path, value):
    """root only: write a sysfs value, returns None or the error text"""
    try:
        with open(P(path), "w") as f:
            f.write(str(value))
        return None
    except OSError as e:
        return "%s: %s" % (path, e.strerror or e)


def exists(path):
    return os.path.exists(P(path))


def g(pattern):
    return sorted(x[len(SYSROOT):] for x in glob.glob(P(pattern)))


def have(prog):
    return shutil.which(prog) is not None


def run(cmd, timeout=20, inp=None):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, input=inp)
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except Exception as e:  # missing program, time-out
        return 127, str(e)


# ------------------------------------------------------------------ settings (root-written)
DEFAULTS = {
    "profile": "balanced",              # silent | balanced | performance | overboost | custom
    "auto_profile": {"enabled": False, "ac": "performance", "battery": "silent"},
    "custom": {"ppd": "balanced", "governor": "powersave", "epp": "balance_performance",
               "turbo": True, "min_perf": 0, "max_perf": 100, "fan": "auto"},
    "fan": {"mode": "auto", "reduced_duty": False, "always_on": False,
            "curve": [[40, 0], [55, 25], [65, 40], [75, 60], [82, 80], [88, 100]]},
    "charge_limit": 100,
    "fn_lock": None, "super_key_lock": None,
    "lightbar": None,                   # {"on": bool, "color": "rgb 0-9", "rainbow": bool}
    "camera_enabled": True,
    "touchpad_enabled": True,
    "wifi_powersave": None,
    "keyboard": None,                   # last applied keyboard profile (restored at boot)
    "aspm_policy": None,                # PCIe ASPM policy applied at boot (needs Native ASPM in the BIOS)
    "hotkeys": True,                    # Fn keyboard-light keys and the performance button
}

PROFILES = {
    # name: power-profiles-daemon profile, governor, EPP, turbo, fan mode, reduced fan duty
    "silent":      {"ppd": "power-saver", "governor": "powersave", "epp": "power",
                    "turbo": False, "min_perf": 0, "max_perf": 70, "fan": "auto", "reduced_duty": True},
    "balanced":    {"ppd": "balanced", "governor": "powersave", "epp": "balance_performance",
                    "turbo": True, "min_perf": 0, "max_perf": 100, "fan": "auto", "reduced_duty": False},
    "performance": {"ppd": "performance", "governor": "performance", "epp": "performance",
                    "turbo": True, "min_perf": 0, "max_perf": 100, "fan": "auto", "reduced_duty": False},
    "overboost":   {"ppd": "performance", "governor": "performance", "epp": "performance",
                    "turbo": True, "min_perf": 30, "max_perf": 100, "fan": "boost", "reduced_duty": False},
}


def load_settings():
    s = json.loads(json.dumps(DEFAULTS))
    try:
        with open(P(SETTINGS)) as f:
            data = json.load(f)
        if isinstance(data, dict):
            for k, v in data.items():
                if k in s:
                    if isinstance(s[k], dict) and isinstance(v, dict):
                        s[k].update(v)
                    else:
                        s[k] = v
    except (OSError, ValueError):
        pass
    return s


# ------------------------------------------------------------------ machine / firmware
def dmi():
    keys = ("sys_vendor", "product_name", "product_version", "board_vendor", "board_name", "board_version",
            "bios_vendor", "bios_version", "bios_date", "bios_release", "ec_firmware_release", "chassis_type")
    return {k: rd("/sys/class/dmi/id/" + k, "") for k in keys}


def bios_build(version=None):
    """QCCFL357.0158.2022.1116.0856 -> 158 (the number the EC driver and XMG use)"""
    m = re.match(r"^[A-Z0-9]+\.(\d{4})\.", version or dmi()["bios_version"])
    return int(m.group(1)) if m else None


def esrt():
    out = []
    for e in g("/sys/firmware/efi/esrt/entries/entry*"):
        out.append({
            "guid": rd(e + "/fw_class", ""),
            "type": {"0": "unknown", "1": "system firmware", "2": "device firmware",
                     "3": "UEFI driver"}.get(rd(e + "/fw_type", ""), rd(e + "/fw_type", "")),
            "version": rd_int(e + "/fw_version", 0),
            "lowest": rd_int(e + "/lowest_supported_fw_version", 0),
            "last_attempt_version": rd_int(e + "/last_attempt_version", 0),
            "last_attempt_status": {"0": "success", "1": "unsuccessful", "2": "insufficient resources",
                                    "3": "incorrect version", "4": "invalid format", "5": "authentication error",
                                    "6": "power event (AC)", "7": "power event (battery)"}
            .get(rd(e + "/last_attempt_status", ""), rd(e + "/last_attempt_status", "")),
        })
    return out


def secure_boot():
    for f in g("/sys/firmware/efi/efivars/SecureBoot-*"):
        try:
            with open(P(f), "rb") as fh:
                return fh.read()[-1] == 1
        except OSError:
            pass
    return None


# ------------------------------------------------------------------ qc71_laptop (EC driver)
QC71_ATTRS = ("fn_lock", "fn_lock_switch", "fan_always_on", "fan_reduced_duty_cycle", "manual_control", "super_key_lock")


def qc71_loaded():
    return exists(QC71) or exists("/sys/module/qc71_laptop")


def qc71():
    d = {"loaded": qc71_loaded()}
    for a in QC71_ATTRS:
        d[a] = rd_int(QC71 + "/" + a)
    d["pwm"] = hwmon_by_name("qc71_laptop.hwmon.pwm")
    d["fan"] = hwmon_by_name("qc71_laptop.hwmon.fan")
    lb = "/sys/class/leds/qc71_laptop::lightbar"
    d["lightbar"] = None if not exists(lb) else {
        "on": rd_int(lb + "/brightness", 0) == 1, "s3": rd_int(lb + "/brightness_s3", 0) == 1,
        "rainbow": rd_int(lb + "/rainbow_mode", 0) == 1, "color": rd(lb + "/color", "999")}
    return d


def module_state():
    """why the EC driver is not there: not installed / not built for this kernel / not loaded"""
    if qc71_loaded():
        return "loaded"
    kver = os.uname().release
    if g("/usr/lib/modules/%s/updates/dkms/qc71_laptop.ko*" % kver) or \
            g("/usr/lib/modules/%s/kernel/drivers/platform/x86/qc71_laptop.ko*" % kver) or \
            g("/usr/lib/modules/%s/extramodules/qc71_laptop.ko*" % kver):
        return "built"
    if g("/usr/src/qc71_laptop-*"):
        return "no-build"
    return "missing"


# ------------------------------------------------------------------ hwmon
def hwmon_list():
    res = []
    for h in g("/sys/class/hwmon/hwmon*"):
        name = rd(h + "/name", "?")
        temps, fans, pwms = [], [], []
        for t in g(h + "/temp*_input"):
            n = t.rsplit("/", 1)[1][:-6]
            v = rd_int(t)
            if v is None:
                continue
            temps.append((rd(h + "/" + n + "_label", n), v / 1000.0))
        for fpath in g(h + "/fan*_input"):
            n = fpath.rsplit("/", 1)[1][:-6]
            v = rd_int(fpath)
            if v is not None:
                fans.append((rd(h + "/" + n + "_label", n), v))
        for ppath in g(h + "/pwm[0-9]"):
            pwms.append((ppath.rsplit("/", 1)[1], rd_int(ppath)))
        res.append({"path": h, "name": name, "temps": temps, "fans": fans, "pwms": pwms,
                    "pwm_enable": rd_int(h + "/pwm1_enable")})
    return res


def hwmon_by_name(name):
    for h in g("/sys/class/hwmon/hwmon*"):
        if rd(h + "/name") == name:
            return h
    return None


def temps_summary(hw=None):
    """{'cpu': package °C, 'pch':.., 'nvme': [..], 'wifi':.., 'ec_cpu':.., 'ec_gpu':.., 'acpi':..}"""
    hw = hw if hw is not None else hwmon_list()
    s = {"nvme": []}
    for h in hw:
        n, t = h["name"], h["temps"]
        if not t:
            continue
        if n == "coretemp":
            pk = [v for lbl, v in t if lbl.startswith("Package")]
            s["cpu"] = pk[0] if pk else max(v for _, v in t)
            s["cores"] = [v for lbl, v in t if lbl.startswith("Core")]
        elif n.startswith("pch_"):
            s["pch"] = t[0][1]
        elif n == "nvme":
            s["nvme"].append(t[0][1])
        elif n == "iwlwifi_1" or n.startswith("iwlwifi"):
            s["wifi"] = t[0][1]
        elif n == "acpitz":
            s["acpi"] = t[0][1]
        elif n == "qc71_laptop.hwmon.fan":
            for lbl, v in t:
                s["ec_cpu" if lbl == "fan1_temp" else "ec_gpu"] = v
    return s


def fans():
    h = hwmon_by_name("qc71_laptop.hwmon.fan")
    if not h:
        return []
    return [rd_int(f, 0) for f in g(h + "/fan*_input")]


# ------------------------------------------------------------------ CPU
def cpu_model():
    try:
        with open(P("/proc/cpuinfo")) as f:
            for line in f:
                if line.startswith("model name"):
                    return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return "CPU"


def cpu_state():
    c0 = CPU + "/cpu0/cpufreq"
    d = {
        "driver": rd(c0 + "/scaling_driver", ""),
        "governor": rd(c0 + "/scaling_governor", ""),
        "governors": (rd(c0 + "/scaling_available_governors", "") or "").split(),
        "epp": rd(c0 + "/energy_performance_preference"),
        "epps": (rd(c0 + "/energy_performance_available_preferences", "") or "").split(),
        "min_khz": rd_int(c0 + "/cpuinfo_min_freq", 0), "max_khz": rd_int(c0 + "/cpuinfo_max_freq", 0),
        "pstate_status": rd(PSTATE + "/status"),
        "no_turbo": rd_int(PSTATE + "/no_turbo"),
        "boost": rd_int(CPU + "/cpufreq/boost"),
        "min_perf": rd_int(PSTATE + "/min_perf_pct"), "max_perf": rd_int(PSTATE + "/max_perf_pct"),
        "freqs": [],
    }
    for c in g(CPU + "/cpu[0-9]*/cpufreq/scaling_cur_freq"):
        d["freqs"].append(rd_int(c, 0) // 1000)
    return d


def ppd_profiles():
    """power-profiles-daemon: (current, [available]) or (None, [])"""
    if not have("powerprofilesctl"):
        return None, []
    rc, out = run(["powerprofilesctl", "list"], timeout=5)
    if rc:
        return None, []
    cur, avail = None, []
    for line in out.splitlines():
        m = re.match(r"^(\*?)\s*([a-z-]+):\s*$", line)
        if m:
            avail.append(m.group(2))
            if m.group(1):
                cur = m.group(2)
    return cur, avail


# ------------------------------------------------------------------ battery / AC
def battery():
    bats = [b for b in g("/sys/class/power_supply/*") if rd(b + "/type") == "Battery" and rd(b + "/scope") != "Device"]
    if not bats:
        return None
    b = bats[0]
    d = {"name": b.rsplit("/", 1)[1], "path": b}
    for k in ("status", "capacity", "cycle_count", "manufacturer", "model_name", "technology",
              "energy_now", "energy_full", "energy_full_design", "power_now",
              "charge_now", "charge_full", "charge_full_design", "current_now", "voltage_now",
              "voltage_min_design", "charge_control_end_threshold"):
        d[k] = rd(b + "/" + k)

    def num(k):
        try:
            return int(d[k])
        except (TypeError, ValueError):
            return None
    v = num("voltage_now") or num("voltage_min_design")
    if num("energy_full") is not None:
        full, design, now = num("energy_full"), num("energy_full_design"), num("energy_now")
        watts = (num("power_now") or 0) / 1e6
    elif num("charge_full") is not None and v:
        full = num("charge_full") * v / 1e6
        design = (num("charge_full_design") or 0) * v / 1e6
        now = (num("charge_now") or 0) * v / 1e6
        watts = (num("current_now") or 0) * v / 1e12
    else:
        full = design = now = None
        watts = 0
    d["wh_full"] = full / 1e6 if full else None
    d["wh_design"] = design / 1e6 if design else None
    d["wh_now"] = now / 1e6 if now else None
    d["health"] = round(100.0 * full / design, 1) if full and design else None
    d["watts"] = abs(watts)
    d["limit"] = num("charge_control_end_threshold")
    hours = None
    if d["watts"] > 0.5 and d["wh_now"] is not None:
        if d["status"] == "Discharging":
            hours = d["wh_now"] / d["watts"]
        elif d["status"] == "Charging" and d["wh_full"]:
            target = d["wh_full"] * (d["limit"] or 100) / 100.0
            hours = max(0.0, target - d["wh_now"]) / d["watts"]
    d["hours"] = hours
    return d


def on_ac():
    for s in g("/sys/class/power_supply/*"):
        if rd(s + "/type") == "Mains":
            return rd(s + "/online") == "1"
    return True


# ------------------------------------------------------------------ GPU
def nvidia():
    """dGPU state without waking it: nvidia-smi is only asked when the GPU is already awake"""
    if not exists(NV_PCI):
        cand = [d for d in g("/sys/bus/pci/devices/*") if rd(d + "/vendor") == "0x10de" and
                (rd(d + "/class", "") or "").startswith("0x03")]
        if not cand:
            return None
        dev = cand[0]
    else:
        dev = NV_PCI
    st = rd(dev + "/power/runtime_status", "unknown")
    d = {"runtime": st, "pci": dev.rsplit("/", 1)[1]}
    if st == "active" and have("nvidia-smi"):
        rc, out = run(["nvidia-smi", "--query-gpu=name,temperature.gpu,utilization.gpu,power.draw,"
                       "clocks.gr,memory.used,memory.total,pstate", "--format=csv,noheader,nounits"], timeout=4)
        if rc == 0 and out.strip():
            f = [x.strip() for x in out.strip().splitlines()[0].split(",")]
            keys = ("name", "temp", "util", "watts", "clock", "mem_used", "mem_total", "pstate")
            d.update(dict(zip(keys, f)))
    return d


# ------------------------------------------------------------------ USB devices: camera, keyboard
def usb_devices():
    res = []
    for d in g("/sys/bus/usb/devices/*"):
        base = d.rsplit("/", 1)[1]
        if ":" in base or not exists(d + "/idVendor"):
            continue
        drivers = set()
        for i in g(d + "/" + base + ":*/driver"):
            try:
                drivers.add(os.path.basename(os.readlink(P(i))))
            except OSError:
                pass
        res.append({"path": d, "id": base, "vendor": rd(d + "/idVendor", ""), "product": rd(d + "/idProduct", ""),
                    "bcd": rd(d + "/bcdDevice", ""), "name": rd(d + "/product", ""), "maker": rd(d + "/manufacturer", ""),
                    "authorized": rd(d + "/authorized", "1") == "1", "drivers": drivers})
    return res


def cameras():
    """built-in webcams: USB devices with a video interface (class 0e) or bound to uvcvideo"""
    out = []
    for d in usb_devices():
        classes = {rd(i + "/bInterfaceClass", "") for i in g(d["path"] + "/" + d["id"] + ":*")}
        if "uvcvideo" in d["drivers"] or "0e" in classes or "camera" in d["name"].lower() or "webcam" in d["name"].lower():
            out.append(d)
    return out


def touchpads():
    """touchpads (and the mouse input of the same device): an inhibited input device sends no events
    (Linux 5.11+, /sys/class/input/input*/inhibited; root writes it)"""
    pads, parents = [], set()
    for d in g("/sys/class/input/input*"):
        if re.search(r"touch ?pad|trackpad|clickpad|glidepoint", rd(d + "/name", ""), re.I) and exists(d + "/inhibited"):
            try:
                parents.add(os.path.realpath(P(d + "/device")))
            except OSError:
                pass
    for d in g("/sys/class/input/input*"):
        if not exists(d + "/inhibited"):
            continue
        try:
            par = os.path.realpath(P(d + "/device"))
        except OSError:
            continue
        if par in parents:
            pads.append({"path": d, "name": rd(d + "/name", ""), "inhibited": rd(d + "/inhibited", "0") == "1"})
    return pads


def ite_keyboard():
    for d in usb_devices():
        if d["vendor"] == ITE_VENDOR and d["product"] in ITE_PRODUCTS:
            return d
    return None


def ite_kernel_driver():
    """the HID driver bound to the ITE controller: 'hid-generic' is normal; a vendor driver
    (e.g. ite_8291 from tuxedo-drivers) takes the device away from user space"""
    for d in g("/sys/bus/hid/devices/*"):
        name = d.rsplit("/", 1)[1].upper()
        if any((":048D:%s." % pid.upper()) in name for pid in ITE_PRODUCTS):
            try:
                return os.path.basename(os.readlink(P(d + "/driver")))
            except OSError:
                return "none"
    return None


def kbd_leds():
    """simple (non-RGB) keyboard backlights from the LED class"""
    return [x for x in g("/sys/class/leds/*") if "kbd_backlight" in x]


# ------------------------------------------------------------------ memory / disks
def meminfo():
    m = {}
    try:
        with open(P("/proc/meminfo")) as f:
            for line in f:
                k, v = line.split(":", 1)
                m[k] = int(v.split()[0]) * 1024
    except OSError:
        pass
    return m


def rfkill():
    """[{type, name, soft, hard}] from sysfs (no root needed)"""
    out = []
    for r in g("/sys/class/rfkill/rfkill*"):
        out.append({"type": rd(r + "/type", ""), "name": rd(r + "/name", ""),
                    "soft": rd(r + "/soft") == "1", "hard": rd(r + "/hard") == "1", "path": r})
    return out


# ------------------------------------------------------------------ Linux integration
ASPM_POLICY = "/sys/module/pcie_aspm/parameters/policy"
NV_MODPROBE = "/etc/modprobe.d/xmg-nvidia-rtd3.conf"
NV_UDEV = "/etc/udev/rules.d/80-xmg-nvidia-pm.rules"
SETUP_VAR = "/sys/firmware/efi/efivars/Setup-ec87d643-eba4-4bb5-a1e5-3f3e36b20da9"


def aspm():
    """{'policy', 'choices', 'os_control'}: os_control is False when the BIOS keeps ASPM
    (FADT "no ASPM", BIOS setting Native ASPM = Disabled): the per-link files then don't exist"""
    raw = rd(ASPM_POLICY, "") or ""
    choices = [x.strip("[]") for x in raw.split()]
    cur = next((x.strip("[]") for x in raw.split() if x.startswith("[")), None)
    ctl = bool(g("/sys/bus/pci/devices/*/link/l1_aspm"))
    return {"policy": cur, "choices": choices, "os_control": ctl}


def nvidia_pm():
    gpu = nvidia() or {}
    dev = "/sys/bus/pci/devices/" + gpu["pci"] if gpu.get("pci") else None
    param = None
    for line in (rd("/proc/driver/nvidia/params", "") or "").splitlines():
        if line.startswith("DynamicPowerManagement:"):
            param = line.split(":", 1)[1].strip()
    other = []
    for f in g("/etc/modprobe.d/*.conf") + g("/usr/lib/modprobe.d/*.conf"):
        if f != NV_MODPROBE and "NVreg_DynamicPowerManagement" in (rd(f, "") or ""):
            other.append(f)
    return {"present": bool(gpu), "runtime": gpu.get("runtime"), "param": param,
            "control": rd(dev + "/power/control") if dev else None,
            "configured": exists(NV_MODPROBE), "other_files": other,
            "suspended_time": rd_int(dev + "/power/runtime_suspended_time") if dev else None}


# BIOS 0158 settings that matter for Linux: (name, offset, size, recommended or None, {value: text}, why)
BIOS_LINUX = [
    ("Native ASPM", 0x6, 1, 1, {0: "BIOS controls", 1: "OS controls", 2: "Auto"},
     "Lets Linux manage PCIe link power saving (ASPM policy below). Disabled keeps it in the BIOS."),
    ("Native PCIe control", 0x5, 1, 1, {0: "off", 1: "on"},
     "Hot-plug, power events and error reporting handled by Linux."),
    ("Modern standby (S0ix)", 0x14, 1, 0, {0: "off (S3)", 1: "on"},
     "Classic S3 sleep is the more reliable choice on this board under Linux."),
    ("ACPI sleep state", 0x1243, 2, 2, {0: "suspend disabled", 2: "S3"}, "Suspend to RAM."),
    ("ACPI D3Cold", 0x425, 1, 1, {0: "off", 1: "on"},
     "Needed for the NVIDIA GPU and NVMe to power off completely when idle."),
    ("Thunderbolt OS support", 0x512, 1, 2, {0: "BIOS assist", 1: "native", 2: "native + RTD3"},
     "Native enumeration with runtime power-off of the Thunderbolt controller."),
    ("Thunderbolt OS security", 0x57C, 1, 1, {0: "off", 1: "on"}, "Linux (boltd) authorizes devices."),
    ("Firmware TPM (PTT)", 0x8EF, 1, 1, {0: "dTPM", 1: "PTT"}, "TPM 2.0 for disk unlock (systemd-cryptenroll)."),
    ("TPM state", 0x1222, 1, 1, {0: "off", 1: "on"}, ""),
    ("CSM (legacy boot)", 0x12D9, 1, 0, {0: "off", 1: "on"}, "Pure UEFI boot."),
    ("VT-x", 0x766, 1, None, {0: "off", 1: "on"}, "Needed for virtual machines."),
    ("VT-d (IOMMU)", 0xA17, 1, None, {0: "off", 1: "on"}, "Needed for device passthrough."),
    ("Overclocking lock", 0x78C, 1, None, {0: "unlocked", 1: "locked"},
     "Unlocked means undervolting from Linux is possible."),
    ("Primary display", 0xA45, 1, 4, {0: "iGPU", 1: "PEG", 2: "PCI", 3: "Auto", 4: "Switchable (Optimus)"},
     "Leave on switchable: the internal panel is wired to the Intel GPU."),
]


def bios_linux_values(raw):
    """raw = the Setup variable content (without the 4 attribute bytes)"""
    out = []
    for name, off, size, rec, names, why in BIOS_LINUX:
        v = int.from_bytes(raw[off:off + size], "little") if len(raw) >= off + size else None
        out.append({"name": name, "offset": off, "size": size, "value": v, "recommended": rec,
                    "text": names.get(v, str(v)) if v is not None else "?",
                    "rec_text": names.get(rec, "") if rec is not None else "", "why": why,
                    "ok": rec is None or v == rec})
    return out

