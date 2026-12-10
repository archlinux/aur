#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# XMG Control Center - a Linux control center for the XMG / Intel LAPQC71 laptops
#   Dashboard | Power & CPU | Fans | Keyboard | Battery | Wireless | Camera | BIOS & drivers
# Runs as the user. Changes go through /usr/lib/xmg-control-center/helper (pkexec, no password for
# active wheel users) and helper-firmware (pkexec, administrator password every time).
import json
import logging
import logging.handlers
import os
import platform
import re
import shutil
import subprocess
import sys
import time
import traceback

sys.path.insert(0, os.environ.get("XMGCC_LIB", "/usr/lib/xmg-control-center"))
import anim  # noqa: E402
import hw  # noqa: E402
import i18n  # noqa: E402
import kbd  # noqa: E402

from PyQt6.QtCore import QPointF, QRectF, QSize, Qt, QThread, QTimer, QUrl, pyqtSignal  # noqa: E402
from PyQt6.QtGui import (QBrush, QColor, QDesktopServices, QFont, QIcon, QLinearGradient, QPainter, QPainterPath,  # noqa: E402
                         QPen, QPixmap)
from PyQt6.QtWidgets import (QAbstractItemView, QApplication, QButtonGroup, QCheckBox, QColorDialog,  # noqa: E402
                             QComboBox, QDialog, QDialogButtonBox, QFileDialog, QFrame, QGridLayout,
                             QHBoxLayout, QHeaderView, QInputDialog, QLabel, QLineEdit, QListWidget,
                             QListWidgetItem, QMainWindow, QMessageBox, QPushButton, QRadioButton,
                             QScrollArea, QSlider, QStackedWidget, QTableWidget,
                             QTableWidgetItem, QTabWidget, QVBoxLayout, QWidget)

try:
    import psutil
except ImportError:
    psutil = None

APP = "xmg-control-center"
LIB = os.environ.get("XMGCC_LIB", "/usr/lib/xmg-control-center")
HELPER = LIB + "/helper"
HELPER_FW = LIB + "/helper-firmware"
ROOT = os.geteuid() == 0
CFG = os.path.join(os.environ.get("XDG_CONFIG_HOME", os.path.expanduser("~/.config")), APP)
USER_KBD = os.path.join(CFG, "keyboard-profiles.json")
APP_CFG = os.path.join(CFG, "app.json")
VERSION = "1.5.0"
LOG_DIR = os.path.join(os.environ.get("XDG_STATE_HOME", os.path.expanduser("~/.local/state")), APP)
LOG_FILE = os.path.join(LOG_DIR, "xmg-control-center-log.txt")
log = logging.getLogger("xmgcc")


# ---------------------------------------------------------------- log file
def app_cfg():
    try:
        with open(APP_CFG) as fh:
            d = json.load(fh)
            return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def save_app_cfg(**kw):
    d = app_cfg()
    d.update(kw)
    os.makedirs(CFG, exist_ok=True)
    with open(APP_CFG, "w") as fh:
        json.dump(d, fh, indent=1)


def setup_logging():
    """~/.local/state/xmg-control-center/xmg-control-center-log.txt, 1 MB, 2 old copies kept"""
    os.makedirs(LOG_DIR, exist_ok=True)
    h = logging.handlers.RotatingFileHandler(LOG_FILE, maxBytes=1_000_000, backupCount=2, encoding="utf-8")
    h.setFormatter(logging.Formatter("%(asctime)s %(levelname)-7s %(name)s: %(message)s", "%Y-%m-%d %H:%M:%S"))
    root = logging.getLogger("xmgcc")
    root.handlers[:] = [h]
    root.propagate = False
    set_debug(bool(app_cfg().get("debug")))

    def hook(t, v, tb):
        log.critical("uncaught exception:\n%s", "".join(traceback.format_exception(t, v, tb)))
        sys.__excepthook__(t, v, tb)
    sys.excepthook = hook


def set_debug(on):
    logging.getLogger("xmgcc").setLevel(logging.DEBUG if on else logging.INFO)
    kbd.TRAFFIC = (lambda kind, direction, data: logging.getLogger("xmgcc.usb").debug(
        "%s %s %s", kind, direction, " ".join("%02x" % x for x in data))) if on else None


def redact(cmd):
    out, hide = [], False
    for a in cmd:
        out.append("********" if hide else a)
        hide = a == "password"
    return " ".join(out)


def open_log():
    for hd in logging.getLogger("xmgcc").handlers:
        hd.flush()
    if not os.path.exists(LOG_FILE):
        open(LOG_FILE, "a").close()
    if not QDesktopServices.openUrl(QUrl.fromLocalFile(LOG_FILE)):
        for ed in ("kate", "kwrite", "gnome-text-editor", "mousepad", "xdg-open"):
            if shutil.which(ed):
                subprocess.Popen([ed, LOG_FILE], start_new_session=True)
                break


def system_report():
    """append a diagnostic snapshot to the log (runs as the user, nothing is changed)"""
    lines = ["", "=" * 78, "SYSTEM REPORT  %s  (XMG Control Center %s)" % (time.strftime("%Y-%m-%d %H:%M:%S"), VERSION),
             "=" * 78]
    d = hw.dmi()
    lines.append("board %s %s, BIOS %s (%s), EC %s" % (d["board_vendor"], d["board_name"], d["bios_version"],
                                                     d["bios_date"], d["ec_firmware_release"]))
    lines.append("kernel %s, python %s" % (os.uname().release, platform.python_version()))
    lines.append("EC driver state: %s" % hw.module_state())
    it = hw.ite_keyboard()
    lines.append("ITE controller: %s, HID driver: %s" % (
        ("%s:%s rev %s at USB %s" % (it["vendor"], it["product"], it["bcd"], it["id"])) if it else "not found",
        hw.ite_kernel_driver()))
    try:
        lines.append("processes holding the ITE device: %s" % (kbd.holders() or "none found"))
    except Exception as e:      # noqa: BLE001
        lines.append("holders: %s" % e)
    ite = hw.ite_keyboard()
    if ite:
        bus, dev = hw.rd(ite["path"] + "/busnum"), hw.rd(ite["path"] + "/devnum")
        if bus and dev:
            node = "/dev/bus/usb/%03d/%03d" % (int(bus), int(dev))
            lines.append("$ ls -l %s\n%s" % (node, hw.run(["ls", "-l", node])[1].strip()))
            if shutil.which("getfacl"):
                lines.append("$ getfacl %s\n%s" % (node, hw.run(["getfacl", "-p", node])[1].strip()))
    cmds = [
        ["lsusb", "-d", "048d:"],
        ["sh", "-c", "lsmod | grep -iE 'qc71|ite_|ite8291|tuxedo|clevo|uniwill|usbhid|hid_generic' || true"],
        ["dkms", "status"],
        ["systemctl", "--no-pager", "status", "xmg-ccd.service", "-n", "0"],
        ["journalctl", "-b", "-u", "xmg-ccd.service", "-n", "80", "--no-pager"],
        ["sh", "-c", "journalctl -k -b --no-pager | grep -iE 'qc71|ite_8291|ite8291|048d|tuxedo|usb 1-' | tail -n 40"],
        ["powerprofilesctl"],
        ["sh", "-c", "pacman -Q xmg-control-center qc71-laptop-dkms python-pyusb tuxedo-drivers-dkms openrgb 2>&1"],
        ["cat", hw.SETTINGS],
    ]
    for c in cmds:
        rc, out = hw.run(c, timeout=20)
        lines.append("$ %s   (exit %d)\n%s" % (" ".join(c), rc, out.rstrip()))
    lines.append("=" * 78)
    log.info("\n".join(lines))
    return 0, ""

# ---------------------------------------------------------------- XMG green / black
C = {
    "bg": "#07090a", "panel": "#0f1312", "card": "#141a18", "line": "#22302a", "hover": "#1b2420",
    "green": "#8dc63f", "green_hi": "#b4f05a", "green_dim": "#4f7a23", "text": "#e8efe9",
    "muted": "#86958c", "warn": "#f2b33d", "hot": "#ff5a4e",
}

QSS = """
* { color: %(text)s; font-size: 10pt; }
QMainWindow, QWidget#root { background: %(bg)s; }
QWidget#side { background: %(panel)s; border-right: 1px solid %(line)s; }
QListWidget#nav { background: transparent; border: none; outline: 0; }
QListWidget#nav::item { padding: 10px 14px; margin: 2px 8px; border-radius: 6px; color: %(muted)s; }
QListWidget#nav::item:hover { background: %(hover)s; color: %(text)s; }
QListWidget#nav::item:selected { background: %(hover)s; color: %(green_hi)s; border-left: 3px solid %(green)s; }
QLabel#brand { font-size: 22pt; font-weight: 900; color: %(green)s; letter-spacing: 3px; }
QLabel#brandsub { color: %(muted)s; font-size: 9pt; }
QLabel#h1 { font-size: 17pt; font-weight: 700; }
QLabel#h2 { font-size: 11.5pt; font-weight: 700; color: %(green)s; }
QLabel#muted, QLabel.muted { color: %(muted)s; }
QLabel#big { font-size: 20pt; font-weight: 800; }
QLabel#ok { color: %(green)s; } QLabel#bad { color: %(hot)s; } QLabel#warn { color: %(warn)s; }
QFrame#card { background: %(card)s; border: 1px solid %(line)s; border-radius: 10px; }
QFrame#tile { background: %(card)s; border: 1px solid %(line)s; border-radius: 10px; }
QFrame#tile[active="true"] { border: 2px solid %(green)s; background: #17211a; }
QPushButton { background: %(hover)s; border: 1px solid %(line)s; border-radius: 6px; padding: 7px 14px; }
QPushButton:hover { border-color: %(green_dim)s; }
QPushButton:pressed { background: %(line)s; }
QPushButton:disabled { color: #4c5852; border-color: #18201c; }
QPushButton#primary { background: %(green)s; color: #08100a; border: none; font-weight: 700; }
QPushButton#primary:hover { background: %(green_hi)s; }
QPushButton#danger { border-color: #6b2a24; color: #ffb3ab; }
QPushButton:checked { background: #1d2c1d; border: 1px solid %(green)s; color: %(green_hi)s; }
QComboBox, QSpinBox, QLineEdit { background: #0b0f0d; border: 1px solid %(line)s; border-radius: 6px; padding: 5px 8px; }
QComboBox:focus, QSpinBox:focus, QLineEdit:focus { border-color: %(green)s; }
QComboBox QAbstractItemView { background: %(card)s; selection-background-color: %(green_dim)s; border: 1px solid %(line)s; }
QSlider::groove:horizontal { height: 4px; background: %(line)s; border-radius: 2px; }
QSlider::sub-page:horizontal { background: %(green)s; border-radius: 2px; }
QSlider::handle:horizontal { background: %(text)s; border: 2px solid %(green)s; width: 14px; height: 14px; margin: -7px 0; border-radius: 9px; }
QCheckBox::indicator, QRadioButton::indicator { width: 16px; height: 16px; }
QCheckBox::indicator { border: 1px solid %(muted)s; border-radius: 4px; background: #0b0f0d; }
QCheckBox::indicator:checked { background: %(green)s; border-color: %(green)s; }
QRadioButton::indicator { border: 1px solid %(muted)s; border-radius: 8px; background: #0b0f0d; }
QRadioButton::indicator:checked { background: %(green)s; border: 3px solid #0b0f0d; border-radius: 8px; }
QTableWidget, QListWidget { background: #0b0f0d; border: 1px solid %(line)s; border-radius: 6px; gridline-color: %(line)s; }
QTableWidget::item:selected, QListWidget::item:selected { background: %(green_dim)s; }
QHeaderView::section { background: %(card)s; color: %(muted)s; border: none; border-bottom: 1px solid %(line)s; padding: 5px; }
QTabWidget::pane { border: 1px solid %(line)s; border-radius: 8px; top: -1px; }
QTabBar::tab { background: transparent; color: %(muted)s; padding: 8px 16px; border-bottom: 2px solid transparent; }
QTabBar::tab:selected { color: %(green_hi)s; border-bottom: 2px solid %(green)s; }
QScrollArea { border: none; background: transparent; }
QScrollBar:vertical { background: transparent; width: 10px; }
QScrollBar::handle:vertical { background: %(line)s; border-radius: 5px; min-height: 30px; }
QScrollBar::add-line, QScrollBar::sub-line { height: 0; }
QToolTip { background: %(card)s; color: %(text)s; border: 1px solid %(green_dim)s; }
QStatusBar { background: %(panel)s; color: %(muted)s; border-top: 1px solid %(line)s; }
""" % C

# line icons (24x24, drawn with the accent colour)
ICONS = {
    "dashboard": "M4 13a8 8 0 1 1 16 0 M12 13l4-4 M7 17h10",
    "power": "M12 3v8 M7.5 6.5a7 7 0 1 0 9 0",
    "fans": "M12 12m-2 0a2 2 0 1 0 4 0a2 2 0 1 0-4 0 M12 10c0-4 1-6 4-6s3 4-2 6 M14 12c4 0 6 1 6 4s-4 3-6-2 "
            "M12 14c0 4-1 6-4 6s-3-4 2-6 M10 12c-4 0-6-1-6-4s4-3 6 2",
    "keyboard": "M3 7h18v10H3z M6 10h1 M9 10h1 M12 10h1 M15 10h1 M18 10h0.5 M7 14h10",
    "battery": "M3 8h15v8H3z M18 11h2v2h-2 M5 10h7v4H5z",
    "wireless": "M2.5 9a14 14 0 0 1 19 0 M5.5 12.5a9 9 0 0 1 13 0 M8.5 16a4.5 4.5 0 0 1 7 0 M12 19.5h0.01",
    "camera": "M3 8h4l2-2h6l2 2h4v11H3z M12 13.5m-3 0a3 3 0 1 0 6 0a3 3 0 1 0-6 0",
    "linux": "M3 5h18v14H3z M7 10l3 2.5L7 15 M12 15h5",
    "bios": "M7 7h10v10H7z M10 10h4v4h-4z M9 4v3 M12 4v3 M15 4v3 M9 17v3 M12 17v3 M15 17v3 M4 9h3 M4 12h3 "
            "M4 15h3 M17 9h3 M17 12h3 M17 15h3",
}


def svg_icon(name, color=C["green"], size=22):
    from PyQt6.QtSvg import QSvgRenderer
    from PyQt6.QtCore import QByteArray
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="%s" '
           'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="%s"/></svg>'
           % (color, ICONS[name]))
    pm = QPixmap(size, size)
    pm.fill(Qt.GlobalColor.transparent)
    p = QPainter(pm)
    QSvgRenderer(QByteArray(svg.encode())).render(p)
    p.end()
    return QIcon(pm)


# ---------------------------------------------------------------- small helpers
class Job(QThread):
    done = pyqtSignal(int, str)

    def __init__(self, fn):
        super().__init__()
        self.fn = fn

    def run(self):
        try:
            rc, out = self.fn()
        except Exception as e:      # noqa: BLE001
            log.exception("background job failed")
            rc, out = 1, str(e)
        self.done.emit(rc, out or "")


_jobs = set()


def background(fn, done=None):
    j = Job(fn)
    _jobs.add(j)

    def fin(rc, out):
        _jobs.discard(j)
        if done:
            done(rc, out)
    j.done.connect(fin)
    j.start()
    return j


def helper_cmd(args, firmware=False):
    exe = HELPER_FW if firmware else HELPER
    return ([exe] if ROOT else ["pkexec", exe]) + [str(a) for a in args]


def label(text="", obj=None, wrap=False):
    lb = QLabel(text)
    if obj:
        lb.setObjectName(obj)
    if wrap:
        lb.setWordWrap(True)
    return lb


def card(title=None):
    f = QFrame()
    f.setObjectName("card")
    v = QVBoxLayout(f)
    v.setContentsMargins(16, 14, 16, 16)
    v.setSpacing(10)
    if title:
        v.addWidget(label(title, "h2"))
    return f, v


def hrow(*widgets, stretch=True):
    h = QHBoxLayout()
    h.setSpacing(8)
    for w in widgets:
        if isinstance(w, int):
            h.addSpacing(w)
        elif w is None:
            h.addStretch(1)
        else:
            h.addWidget(w)
    if stretch:
        h.addStretch(1)
    return h


def fmt_t(v):
    return "–" if v is None else "%.0f °C" % v


def service_state():
    """(active, enabled) of xmg-ccd.service"""
    a = hw.run(["systemctl", "is-active", "xmg-ccd.service"], timeout=5)[1].strip().splitlines()
    e = hw.run(["systemctl", "is-enabled", "xmg-ccd.service"], timeout=5)[1].strip().splitlines()
    return (a[0] if a else "unknown"), (e[0] if e else "unknown")


def terminal(cmd):
    """open a terminal window running cmd (bash), waits for Enter at the end"""
    script = cmd + '; echo; read -rp "Done - press Enter to close this window "'
    for t in (["konsole", "--hide-menubar", "-e"], ["kitty"], ["alacritty", "-e"], ["gnome-terminal", "--"],
              ["foot"], ["xterm", "-e"]):
        if shutil.which(t[0]):
            subprocess.Popen(t + ["bash", "-c", script], start_new_session=True)
            return True
    return False


# ---------------------------------------------------------------- monitor
class Monitor(QThread):
    tick = pyqtSignal(dict)

    def __init__(self):
        super().__init__()
        self.n = 0
        self.prev = None
        self.running = True

    def cpu_percent(self):
        if psutil:
            return psutil.cpu_percent(), psutil.cpu_percent(percpu=True)
        with open(hw.P("/proc/stat")) as f:
            lines = [ln.split() for ln in f if ln.startswith("cpu")]
        cur = [(int(x[4]) + int(x[5]), sum(int(v) for v in x[1:8])) for x in lines]
        if not self.prev:
            self.prev = cur
            return 0.0, [0.0] * (len(cur) - 1)
        res = []
        for (i0, t0), (i1, t1) in zip(self.prev, cur):
            dt = max(1, t1 - t0)
            res.append(100.0 * (1 - (i1 - i0) / dt))
        self.prev = cur
        return res[0], res[1:]

    def run(self):
        ppd = None
        gpu = None
        while self.running:
            d = {}
            try:
                hl = hw.hwmon_list()
                d["temps"] = hw.temps_summary(hl)
                d["hwmon"] = hl
                d["fans"] = hw.fans()
                d["cpu"], d["percore"] = self.cpu_percent()
                d["cpustate"] = hw.cpu_state()
                m = hw.meminfo()
                d["mem"] = (m.get("MemTotal", 0) - m.get("MemAvailable", 0), m.get("MemTotal", 1))
                d["bat"] = hw.battery()
                d["ac"] = hw.on_ac()
                if self.n % 3 == 0:
                    gpu = hw.nvidia()
                if self.n % 4 == 0:
                    ppd = hw.ppd_profiles()[0]
                d["gpu"] = gpu
                d["ppd"] = ppd
                d["qc71"] = hw.qc71()
            except Exception as e:      # noqa: BLE001 - keep monitoring
                d["error"] = str(e)
                if str(e) != getattr(self, "last_err", None):
                    self.last_err = str(e)
                    log.exception("monitor")
            self.tick.emit(d)
            self.n += 1
            for _ in range(15):
                if not self.running:
                    return
                time.sleep(0.1)


# ---------------------------------------------------------------- widgets
class Gauge(QWidget):
    """a ring gauge: big value in the middle, label underneath"""

    def __init__(self, title, unit, vmax=100, warn=75, hot=90, fmt="%.0f"):
        super().__init__()
        self.title, self.unit, self.vmax, self.warn, self.hot, self.fmt = title, unit, vmax, warn, hot, fmt
        self.value = None
        self.sub = ""
        self.setMinimumSize(110, 150)

    def set(self, v, sub=""):
        self.value, self.sub = v, sub
        self.update()

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        side = min(self.width(), self.height() - 22)
        r = QRectF((self.width() - side) / 2 + 10, 10, side - 20, side - 20)
        pen = QPen(QColor(C["line"]), 10)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        p.setPen(pen)
        p.drawArc(r, 225 * 16, -270 * 16)
        if self.value is not None:
            frac = max(0.0, min(1.0, float(self.value) / self.vmax))
            col = C["green"] if self.value < self.warn else (C["warn"] if self.value < self.hot else C["hot"])
            pen.setColor(QColor(col))
            p.setPen(pen)
            p.drawArc(r, 225 * 16, int(-270 * 16 * frac))
        p.setPen(QColor(C["text"]))
        f = QFont(self.font())
        f.setPointSizeF(max(12.0, side / 7.0))
        f.setBold(True)
        p.setFont(f)
        txt = "–" if self.value is None else (self.fmt % self.value)
        p.drawText(r.adjusted(0, -8, 0, -8), Qt.AlignmentFlag.AlignCenter, txt)
        f.setPointSizeF(9)
        f.setBold(False)
        p.setFont(f)
        p.setPen(QColor(C["muted"]))
        p.drawText(r.adjusted(0, side / 4.2, 0, 0), Qt.AlignmentFlag.AlignCenter, i18n._(self.unit))
        f.setPointSizeF(10)
        f.setBold(True)
        p.setFont(f)
        p.setPen(QColor(C["text"]))
        p.drawText(QRectF(0, side - 16, self.width(), 20), Qt.AlignmentFlag.AlignCenter, i18n._(self.title))
        if self.sub:
            f.setBold(False)
            f.setPointSizeF(8.5)
            p.setFont(f)
            p.setPen(QColor(C["muted"]))
            p.drawText(QRectF(0, side + 2, self.width(), 18), Qt.AlignmentFlag.AlignCenter, i18n._(self.sub))
        p.end()


class History(QWidget):
    """two-series line chart of the last N samples (0-100)"""

    def __init__(self, series, n=120):
        super().__init__()
        self.series = series  # [(name, colour)]
        self.data = [[] for _ in series]
        self.n = n
        self.setMinimumHeight(140)

    def push(self, *vals):
        for i, v in enumerate(vals):
            self.data[i].append(v)
            del self.data[i][:-self.n]
        self.update()

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        w, h = self.width(), self.height() - 18
        p.setPen(QPen(QColor(C["line"]), 1, Qt.PenStyle.DotLine))
        for y in (0.25, 0.5, 0.75):
            p.drawLine(0, int(h * y), w, int(h * y))
        for (name, col), data in zip(self.series, self.data):
            if len(data) < 2:
                continue
            path = QPainterPath()
            step = w / float(self.n - 1)
            x0 = w - step * (len(data) - 1)
            for i, v in enumerate(data):
                pt = QPointF(x0 + i * step, h - h * max(0, min(100, v or 0)) / 100.0)
                path.moveTo(pt) if i == 0 else path.lineTo(pt)
            fill = QPainterPath(path)
            fill.lineTo(w, h)
            fill.lineTo(x0, h)
            g = QLinearGradient(0, 0, 0, h)
            c = QColor(col)
            c.setAlpha(70)
            g.setColorAt(0, c)
            c.setAlpha(0)
            g.setColorAt(1, c)
            p.fillPath(fill, QBrush(g))
            p.setPen(QPen(QColor(col), 2))
            p.drawPath(path)
        x = 4
        for name, col in self.series:
            p.setPen(QColor(col))
            p.drawText(x, h + 15, "▬ " + i18n._(name))
            x += 14 + p.fontMetrics().horizontalAdvance("▬ " + i18n._(name)) + 10
        p.end()


class Bars(QWidget):
    """per-core load/frequency bars"""

    def __init__(self):
        super().__init__()
        self.vals, self.labels = [], []
        self.setMinimumHeight(110)

    def set(self, vals, labels):
        self.vals, self.labels = vals, labels
        self.update()

    def paintEvent(self, _):
        if not self.vals:
            return
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        n = len(self.vals)
        w, h = self.width(), self.height() - 18
        bw = w / float(n)
        for i, v in enumerate(self.vals):
            r = QRectF(i * bw + 3, 0, bw - 6, h)
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(QColor(C["line"]))
            p.drawRoundedRect(r, 3, 3)
            fh = h * max(0, min(100, v)) / 100.0
            p.setBrush(QColor(C["green"] if v < 85 else C["warn"]))
            p.drawRoundedRect(QRectF(r.x(), h - fh, r.width(), fh), 3, 3)
            p.setPen(QColor(C["muted"]))
            p.drawText(QRectF(r.x() - 4, h + 2, r.width() + 8, 16), Qt.AlignmentFlag.AlignCenter,
                       self.labels[i] if i < len(self.labels) else "")
        p.end()


class CurveEditor(QWidget):
    """fan curve: drag points (temperature -> fan %), double-click adds, right-click removes"""
    changed = pyqtSignal()

    T0, T1 = 20, 100

    def __init__(self):
        super().__init__()
        self.pts = [[40, 0], [60, 30], [75, 60], [88, 100]]
        self.drag = None
        self.now = None
        self.setMinimumHeight(260)
        self.setMouseTracking(True)

    def area(self):
        return QRectF(44, 12, self.width() - 60, self.height() - 44)

    def to_px(self, t, d):
        a = self.area()
        return QPointF(a.left() + a.width() * (t - self.T0) / (self.T1 - self.T0), a.bottom() - a.height() * d / 100.0)

    def from_px(self, pt):
        a = self.area()
        t = self.T0 + (pt.x() - a.left()) / a.width() * (self.T1 - self.T0)
        d = (a.bottom() - pt.y()) / a.height() * 100
        return int(round(max(self.T0, min(self.T1, t)))), int(round(max(0, min(100, d))))

    def set_points(self, pts):
        self.pts = sorted([list(map(int, p)) for p in pts])
        self.update()

    def set_now(self, t):
        self.now = t
        self.update()

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        a = self.area()
        p.setPen(QPen(QColor(C["line"]), 1))
        for t in range(self.T0, self.T1 + 1, 10):
            x = self.to_px(t, 0).x()
            p.drawLine(QPointF(x, a.top()), QPointF(x, a.bottom()))
            p.setPen(QColor(C["muted"]))
            p.drawText(QRectF(x - 20, a.bottom() + 4, 40, 16), Qt.AlignmentFlag.AlignCenter, "%d°" % t)
            p.setPen(QPen(QColor(C["line"]), 1))
        for d in range(0, 101, 25):
            y = self.to_px(self.T0, d).y()
            p.drawLine(QPointF(a.left(), y), QPointF(a.right(), y))
            p.setPen(QColor(C["muted"]))
            p.drawText(QRectF(0, y - 8, 38, 16), Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter, "%d%%" % d)
            p.setPen(QPen(QColor(C["line"]), 1))
        # danger zone
        hot = QColor(C["hot"])
        hot.setAlpha(28)
        p.fillRect(QRectF(self.to_px(92, 0).x(), a.top(), a.right() - self.to_px(92, 0).x(), a.height()), hot)
        path = QPainterPath(self.to_px(self.T0, self.pts[0][1]))
        for t, d in self.pts:
            path.lineTo(self.to_px(t, d))
        path.lineTo(self.to_px(self.T1, 100 if self.pts[-1][0] < 92 else self.pts[-1][1]))
        p.setPen(QPen(QColor(C["green"]), 2.5))
        p.drawPath(path)
        p.setBrush(QColor(C["bg"]))
        for t, d in self.pts:
            p.setPen(QPen(QColor(C["green_hi"]), 2))
            p.drawEllipse(self.to_px(t, d), 6, 6)
        if self.now is not None:
            x = self.to_px(max(self.T0, min(self.T1, self.now)), 0).x()
            p.setPen(QPen(QColor(C["warn"]), 1.5, Qt.PenStyle.DashLine))
            p.drawLine(QPointF(x, a.top()), QPointF(x, a.bottom()))
            p.drawText(QPointF(x + 4, a.top() + 12), i18n._("now %.0f°" % self.now))
        p.end()

    def nearest(self, pos):
        for i, (t, d) in enumerate(self.pts):
            q = self.to_px(t, d)
            if abs(q.x() - pos.x()) < 10 and abs(q.y() - pos.y()) < 10:
                return i
        return None

    def mousePressEvent(self, e):
        i = self.nearest(e.position())
        if e.button() == Qt.MouseButton.RightButton and i is not None and len(self.pts) > 2:
            del self.pts[i]
            self.changed.emit()
            self.update()
        elif e.button() == Qt.MouseButton.LeftButton:
            self.drag = i

    def mouseDoubleClickEvent(self, e):
        if len(self.pts) < 9:
            self.pts.append(list(self.from_px(e.position())))
            self.pts.sort()
            self.changed.emit()
            self.update()

    def mouseMoveEvent(self, e):
        if self.drag is None:
            self.setCursor(Qt.CursorShape.PointingHandCursor if self.nearest(e.position()) is not None
                           else Qt.CursorShape.ArrowCursor)
            return
        t, d = self.from_px(e.position())
        lo = self.pts[self.drag - 1][0] + 1 if self.drag > 0 else self.T0
        hi = self.pts[self.drag + 1][0] - 1 if self.drag < len(self.pts) - 1 else self.T1
        dlo = self.pts[self.drag - 1][1] if self.drag > 0 else 0
        dhi = self.pts[self.drag + 1][1] if self.drag < len(self.pts) - 1 else 100
        self.pts[self.drag] = [max(lo, min(hi, t)), max(dlo, min(dhi, d))]
        self.update()

    def mouseReleaseEvent(self, _):
        if self.drag is not None:
            self.drag = None
            self.changed.emit()


class KeyGrid(QWidget):
    """per-key colour editor for the 16 x 6 matrix (drawn top row first)"""
    clicked = pyqtSignal(int, int)

    def __init__(self):
        super().__init__()
        self.keys = {}          # "r,c" -> [r,g,b]
        self.base = [0, 0, 0]
        self.paint = [141, 198, 63]
        self.pick_mode = False
        self.readonly = False
        self.setMinimumHeight(220)
        self.down = False

    def show_frame(self, cmap):
        self.keys = {"%d,%d" % rc: list(col) for rc, col in cmap.items()}
        self.update()

    def cell(self, r, c):
        w = self.width() / float(kbd.COLS)
        h = self.height() / float(kbd.ROWS)
        y = (kbd.ROWS - 1 - r) * h
        return QRectF(c * w + 2, y + 2, w - 4, h - 4)

    def at(self, pos):
        for r in range(kbd.ROWS):
            for c in range(kbd.COLS):
                if self.cell(r, c).contains(pos):
                    return r, c
        return None

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        f = QFont(self.font())
        f.setPointSizeF(8)
        p.setFont(f)
        for r in range(kbd.ROWS):
            for c in range(kbd.COLS):
                rect = self.cell(r, c)
                rgb = self.keys.get("%d,%d" % (r, c), self.base)
                col = QColor(*rgb)
                p.setPen(QPen(QColor(C["line"]), 1))
                bg = QColor(C["card"])
                if any(rgb):          # tint the whole key like a lit keycap
                    k = 0.5 if self.readonly else 0.32
                    bg = QColor(int(bg.red() + (rgb[0] - bg.red()) * k), int(bg.green() + (rgb[1] - bg.green()) * k),
                                int(bg.blue() + (rgb[2] - bg.blue()) * k))
                p.setBrush(bg)
                p.drawRoundedRect(rect, 5, 5)
                glow = QColor(col)
                glow.setAlpha(210 if any(rgb) else 0)
                p.setBrush(glow)
                p.setPen(Qt.PenStyle.NoPen)
                p.drawRoundedRect(rect.adjusted(3, rect.height() - 7, -3, -3), 2, 2)
                p.setPen(QColor(C["text"]) if any(rgb) else QColor(C["muted"]))
                p.drawText(rect.adjusted(0, -4, 0, -4), Qt.AlignmentFlag.AlignCenter, kbd.LAYOUT[r][c])
        p.end()

    def mousePressEvent(self, e):
        rc = self.at(e.position())
        if not rc or self.readonly:
            return
        if self.pick_mode:
            self.clicked.emit(*rc)
            return
        self.down = e.button()
        self._apply(rc)

    def mouseMoveEvent(self, e):
        if self.down and not self.pick_mode:
            rc = self.at(e.position())
            if rc:
                self._apply(rc)

    def mouseReleaseEvent(self, _):
        if self.down:
            self.down = False
            self.clicked.emit(-1, -1)

    def _apply(self, rc):
        k = "%d,%d" % rc
        if self.down == Qt.MouseButton.RightButton:
            self.keys.pop(k, None)
        else:
            self.keys[k] = list(self.paint)
        self.update()


class Swatch(QPushButton):
    picked = pyqtSignal(list)

    def __init__(self, rgb=(141, 198, 63)):
        super().__init__()
        self.rgb = list(rgb)
        self.setFixedSize(46, 30)
        self.clicked.connect(self.choose)
        self.refresh()

    def refresh(self):
        r, g, b = self.rgb
        self.setStyleSheet("QPushButton { background: rgb(%d,%d,%d); border: 1px solid %s; border-radius: 6px; }"
                           "QPushButton:disabled { background: rgba(%d,%d,%d,60); border: 1px dashed %s; }"
                           % (r, g, b, C["line"], r, g, b, C["line"]))

    def set(self, rgb):
        self.rgb = list(rgb)
        self.refresh()

    def choose(self):
        c = QColorDialog.getColor(QColor(*self.rgb), self, "Pick a colour")
        if c.isValid():
            self.set([c.red(), c.green(), c.blue()])
            self.picked.emit(self.rgb)


def slider(lo, hi, val, step=1):
    s = QSlider(Qt.Orientation.Horizontal)
    s.setRange(lo, hi)
    s.setSingleStep(step)
    s.setPageStep(step * 5)
    s.setValue(val)
    return s


# ---------------------------------------------------------------- pages
class Page(QScrollArea):
    def __init__(self, win, title, sub=""):
        super().__init__()
        self.win = win
        self.setWidgetResizable(True)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        inner = QWidget()
        inner.setObjectName("root")
        self.v = QVBoxLayout(inner)
        self.v.setContentsMargins(28, 22, 28, 28)
        self.v.setSpacing(16)
        self.v.addWidget(label(title, "h1"))
        if sub:
            self.v.addWidget(label(sub, "muted", wrap=True))
        self.setWidget(inner)

    def finish(self):
        self.v.addStretch(1)

    def on_tick(self, d):
        pass

    def shown(self):
        pass

    def run(self, args, ok_msg=None, done=None, firmware=False):
        self.win.run_helper(args, ok_msg, done, firmware)


class Dashboard(Page):
    def __init__(self, win):
        super().__init__(win, "Dashboard")
        g = QGridLayout()
        g.setSpacing(12)
        self.g_cpu_t = Gauge("CPU", "°C", 105, 80, 92)
        self.g_gpu_t = Gauge("GPU", "°C", 100, 78, 87)
        self.g_load = Gauge("CPU load", "%", 100, 80, 95)
        self.g_mem = Gauge("Memory", "%", 100, 80, 92)
        self.g_fan1 = Gauge("CPU fan", "rpm", 5500, 4200, 5000)
        self.g_fan2 = Gauge("GPU fan", "rpm", 5500, 4200, 5000)
        for i, w in enumerate((self.g_cpu_t, self.g_gpu_t, self.g_load, self.g_mem, self.g_fan1, self.g_fan2)):
            f, v = card()
            v.addWidget(w)
            g.addWidget(f, 0, i)
        self.v.addLayout(g)

        row = QHBoxLayout()
        row.setSpacing(12)
        f, v = card("Load and temperature, last 3 minutes")
        self.hist = History([("CPU load %", C["green"]), ("CPU °C", C["warn"])])
        v.addWidget(self.hist)
        row.addWidget(f, 3)
        f, v = card("Power")
        self.l_profile = label("", "big")
        self.l_power = label("", "muted", wrap=True)
        v.addWidget(self.l_profile)
        v.addWidget(self.l_power)
        qp = QGridLayout()
        self.quick = {}
        for i, name in enumerate(("silent", "balanced", "performance", "overboost")):
            b = QPushButton(name.capitalize())
            b.setCheckable(True)
            b.clicked.connect(lambda _, n=name: self.run(["profile", n], "Profile: " + n))
            qp.addWidget(b, i // 2, i % 2)
            self.quick[name] = b
        v.addLayout(qp)
        v.addStretch(1)
        row.addWidget(f, 2)
        self.v.addLayout(row)

        f, v = card("Devices")
        self.tp_btn = QPushButton("Touchpad on")
        self.tp_btn.setCheckable(True)
        self.tp_btn.clicked.connect(lambda on: self.run(["touchpad", "on" if on else "off"],
                                                        "Touchpad " + ("on" if on else "off"), self.devices_later))
        self.cam_btn = QPushButton("Camera on")
        self.cam_btn.setCheckable(True)
        self.cam_btn.clicked.connect(lambda on: self.run(["camera", "on" if on else "off"],
                                                         "Camera " + ("on" if on else "off"), self.devices_later))
        v.addLayout(hrow(self.tp_btn, self.cam_btn))
        v.addWidget(label("Turned-off devices stay off after a restart. A USB mouse keeps working when the touchpad is off.",
                          "muted", wrap=True))
        self.v.addWidget(f)

        row = QHBoxLayout()
        row.setSpacing(12)
        f, v = card("This laptop")
        self.info = QGridLayout()
        self.info.setHorizontalSpacing(18)
        self.info.setVerticalSpacing(6)
        v.addLayout(self.info)
        row.addWidget(f, 3)
        f, v = card("Sensors")
        self.sensors = label("", wrap=True)
        self.sensors.setTextFormat(Qt.TextFormat.RichText)
        v.addWidget(self.sensors)
        v.addStretch(1)
        row.addWidget(f, 2)
        self.v.addLayout(row)
        self.finish()
        self.fill_info()
        self.devices()

    def shown(self):
        self.devices()

    def devices_later(self, *_a):
        QTimer.singleShot(1200, self.devices)

    def devices(self):
        """touchpad and camera buttons: on / off as the hardware is now"""
        tps = hw.touchpads()
        on = bool(tps) and not all(t["inhibited"] for t in tps)
        self.tp_btn.setEnabled(bool(tps))
        self.tp_btn.setChecked(on)
        self.tp_btn.setText(("Touchpad on" if on else "Touchpad off") if tps else "No touchpad found")
        cams = hw.cameras()
        on = bool(cams) and cams[0]["authorized"]
        self.cam_btn.setEnabled(bool(cams))
        self.cam_btn.setChecked(on)
        self.cam_btn.setText(("Camera on" if on else "Camera off") if cams else "No camera found")

    def fill_info(self):
        d = hw.dmi()
        try:
            with open("/etc/os-release") as fh:
                osr = dict(ln.rstrip().split("=", 1) for ln in fh if "=" in ln)
            distro = osr.get("PRETTY_NAME", "Linux").strip('"')
        except OSError:
            distro = "Linux"
        gpus = []
        for dev in hw.g("/sys/bus/pci/devices/*"):
            if (hw.rd(dev + "/class", "") or "").startswith("0x03"):
                ven = {"0x8086": "Intel", "0x10de": "NVIDIA", "0x1002": "AMD"}.get(hw.rd(dev + "/vendor"), "")
                drv = os.path.basename(os.readlink(hw.P(dev + "/driver"))) if os.path.exists(hw.P(dev + "/driver")) else "no driver"
                gpus.append("%s (%s)" % (ven, drv))
        nv = hw.rd("/sys/module/nvidia/version")
        m = hw.meminfo().get("MemTotal", 0)
        disks = []
        for b in hw.g("/sys/block/nvme*"):
            disks.append("%s %.0f GB" % (hw.rd(b + "/device/model", "NVMe").strip(),
                                          hw.rd_int(b + "/size", 0) * 512 / 1e9))
        build = hw.bios_build(d["bios_version"])
        rows = [
            ("Model", "%s %s" % (d["sys_vendor"], d["product_name"])),
            ("Board", "%s %s" % (d["board_vendor"], d["board_name"])),
            ("BIOS", "%s%s, %s" % (d["bios_version"], " (build %04d)" % build if build else "", d["bios_date"])),
            ("Processor", hw.cpu_model()),
            ("Graphics", ", ".join(gpus) + (" - NVIDIA %s" % nv if nv else "")),
            ("Memory", "%.0f GiB" % (m / 2 ** 30)),
            ("Storage", ", ".join(disks) or "–"),
            ("System", "%s, kernel %s" % (distro, os.uname().release)),
            ("Desktop", ("%s %s" % (os.environ.get("XDG_CURRENT_DESKTOP", ""), os.environ.get("XDG_SESSION_TYPE", ""))).strip() or "–"),
        ]
        for i, (k, val) in enumerate(rows):
            self.info.addWidget(label(k, "muted"), i, 0, Qt.AlignmentFlag.AlignTop)
            lv = label(val, wrap=True)
            lv.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
            self.info.addWidget(lv, i, 1)
        self.info.setColumnStretch(1, 1)

    def on_tick(self, d):
        t = d.get("temps", {})
        self.g_cpu_t.set(t.get("cpu"), "EC %s" % fmt_t(t.get("ec_cpu")) if t.get("ec_cpu") else "")
        gpu = d.get("gpu") or {}
        gt = None
        sub = ""
        if gpu.get("temp"):
            try:
                gt = float(gpu["temp"])
                sub = "%s%% load, %s W" % (gpu.get("util", "?"), gpu.get("watts", "?"))
            except ValueError:
                pass
        elif gpu:
            sub = "asleep" if gpu.get("runtime") == "suspended" else gpu.get("runtime", "")
            gt = t.get("ec_gpu")
        self.g_gpu_t.set(gt, sub)
        cpu = d.get("cpu", 0)
        freqs = (d.get("cpustate") or {}).get("freqs") or []
        self.g_load.set(cpu, "%.1f GHz avg" % (sum(freqs) / len(freqs) / 1000.0) if freqs else "")
        used, tot = d.get("mem", (0, 1))
        self.g_mem.set(100.0 * used / tot, "%.1f / %.1f GiB" % (used / 2 ** 30, tot / 2 ** 30))
        fans = d.get("fans") or []
        nodrv = "" if (d.get("qc71") or {}).get("loaded") else "driver not loaded"
        self.g_fan1.set(fans[0] if len(fans) > 0 else None, nodrv)
        self.g_fan2.set(fans[1] if len(fans) > 1 else None, nodrv)
        self.hist.push(cpu, t.get("cpu"))
        s = hw.load_settings()
        prof = s["profile"]
        if s["auto_profile"].get("enabled"):
            prof = s["auto_profile"]["ac" if d.get("ac") else "battery"]
        self.l_profile.setText(prof.capitalize())
        for n, b in self.quick.items():
            b.setChecked(n == prof)
        bat = d.get("bat") or {}
        cs = d.get("cpustate") or {}
        txt = "%s · governor %s · EPP %s · turbo %s" % (
            "On adapter" if d.get("ac") else "On battery", cs.get("governor", "?"), cs.get("epp") or "–",
            "off" if cs.get("no_turbo") == 1 else "on")
        if bat:
            txt += "\nBattery %s%% %s, %.1f W" % (bat.get("capacity"), (bat.get("status") or "").lower(), bat.get("watts", 0))
        if d.get("ppd"):
            txt += "\npower-profiles-daemon: %s" % d["ppd"]
        self.l_power.setText(txt.replace(" · ", "  |  "))
        lines = []
        for k, name in (("cpu", "CPU package"), ("pch", "Chipset (PCH)"), ("acpi", "ACPI zone"), ("wifi", "Wi-Fi card"),
                        ("ec_cpu", "EC: CPU side"), ("ec_gpu", "EC: GPU side")):
            if t.get(k) is not None:
                lines.append("<tr><td style='color:%s'>%s</td><td align=right>&nbsp;&nbsp;%s</td></tr>" % (C["muted"], i18n._(name), fmt_t(t[k])))
        for i, v in enumerate(t.get("nvme", [])):
            lines.append("<tr><td style='color:%s'>NVMe %d</td><td align=right>&nbsp;&nbsp;%s</td></tr>" % (C["muted"], i + 1, fmt_t(v)))
        self.sensors.setText("<table>%s</table>" % "".join(lines))


class PowerPage(Page):
    DESC = {
        "silent": "Quiet and cool. Turbo off, CPU capped at 70 %, lower idle fan speed.",
        "balanced": "Everyday use. Full turbo when needed, efficient when idle.",
        "performance": "Games and builds. Performance governor and EPP.",
        "overboost": "Maximum. Performance plus fans at full speed.",
        "custom": "Your own CPU settings from below.",
    }

    def __init__(self, win):
        super().__init__(win, "Power and CPU", "Profiles combine power-profiles-daemon, the CPU governor, energy "
                         "preference, turbo and the fans. Changing any CPU setting below switches to Custom.")
        tiles = QHBoxLayout()
        tiles.setSpacing(10)
        self.tiles = {}
        for name in ("silent", "balanced", "performance", "overboost", "custom"):
            t = QFrame()
            t.setObjectName("tile")
            tv = QVBoxLayout(t)
            tv.addWidget(label(name.capitalize(), "h2"))
            tv.addWidget(label(self.DESC[name], "muted", wrap=True))
            b = QPushButton("Use")
            b.clicked.connect(lambda _, n=name: self.run(["profile", n], "Profile: " + n, self.refresh))
            tv.addStretch(1)
            tv.addWidget(b)
            t.setMinimumHeight(150)
            tiles.addWidget(t, 1)
            self.tiles[name] = t
        self.v.addLayout(tiles)

        f, v = card("Switch automatically")
        self.auto = QCheckBox("Change the profile when the adapter is plugged in or removed")
        self.auto_ac = QComboBox()
        self.auto_bat = QComboBox()
        for c in (self.auto_ac, self.auto_bat):
            c.addItems(["silent", "balanced", "performance", "overboost", "custom"])
        v.addWidget(self.auto)
        v.addLayout(hrow(label("On adapter"), self.auto_ac, 20, label("On battery"), self.auto_bat))
        for w in (self.auto, self.auto_ac, self.auto_bat):
            (w.toggled if isinstance(w, QCheckBox) else w.activated).connect(self.save_auto)
        self.v.addWidget(f)

        f, v = card("CPU")
        grid = QGridLayout()
        grid.setHorizontalSpacing(14)
        grid.setVerticalSpacing(10)
        self.l_driver = label("", "muted")
        self.gov = QComboBox()
        self.epp = QComboBox()
        self.ppd = QComboBox()
        self.turbo = QCheckBox("Turbo boost")
        self.minp = slider(0, 100, 0, 5)
        self.maxp = slider(20, 100, 100, 5)
        self.l_minp = label("")
        self.l_maxp = label("")
        grid.addWidget(label("Scaling driver"), 0, 0)
        grid.addWidget(self.l_driver, 0, 1)
        grid.addWidget(label("Governor"), 1, 0)
        grid.addWidget(self.gov, 1, 1)
        grid.addWidget(label("Energy preference (EPP)"), 2, 0)
        grid.addWidget(self.epp, 2, 1)
        grid.addWidget(label("power-profiles-daemon"), 3, 0)
        grid.addWidget(self.ppd, 3, 1)
        grid.addWidget(self.turbo, 4, 1)
        grid.addWidget(label("Minimum performance"), 5, 0)
        grid.addLayout(hrow(self.minp, self.l_minp, stretch=False), 5, 1)
        grid.addWidget(label("Maximum performance"), 6, 0)
        grid.addLayout(hrow(self.maxp, self.l_maxp, stretch=False), 6, 1)
        grid.setColumnStretch(1, 1)
        v.addLayout(grid)
        self.gov.activated.connect(lambda: self.run(["governor", self.gov.currentText()], "Governor: " + self.gov.currentText(), self.refresh))
        self.epp.activated.connect(lambda: self.run(["epp", self.epp.currentText()], "EPP: " + self.epp.currentText(), self.refresh))
        self.ppd.activated.connect(lambda: self.run(["ppd", self.ppd.currentText()], "power-profiles-daemon: " + self.ppd.currentText()))
        self.turbo.clicked.connect(lambda on: self.run(["turbo", "on" if on else "off"], "Turbo " + ("on" if on else "off"), self.refresh))
        for s in (self.minp, self.maxp):
            s.valueChanged.connect(self.perf_labels)
            s.sliderReleased.connect(self.save_perf)
        v.addWidget(label("Core frequencies (MHz)", "muted"))
        self.bars = Bars()
        v.addWidget(self.bars)
        self.v.addWidget(f)
        self.finish()
        self.refresh()

    def perf_labels(self):
        if self.minp.value() > self.maxp.value():
            self.minp.setValue(self.maxp.value())
        self.l_minp.setText("%d %%" % self.minp.value())
        self.l_maxp.setText("%d %%" % self.maxp.value())

    def save_perf(self):
        self.run(["perf", self.minp.value(), self.maxp.value()], "CPU range %d-%d %%" % (self.minp.value(), self.maxp.value()))

    def save_auto(self, *_):
        self.run(["auto-profile", "on" if self.auto.isChecked() else "off", self.auto_ac.currentText(),
                  self.auto_bat.currentText()], "Automatic switching " + ("on" if self.auto.isChecked() else "off"),
                 self.refresh)

    def refresh(self, *_):
        s = hw.load_settings()
        cs = hw.cpu_state()
        cur_ppd, ppds = hw.ppd_profiles()
        for n, t in self.tiles.items():
            t.setProperty("active", "true" if n == s["profile"] else "false")
            t.style().unpolish(t)
            t.style().polish(t)
        for w in (self.auto, self.auto_ac, self.auto_bat, self.gov, self.epp, self.ppd, self.turbo, self.minp, self.maxp):
            w.blockSignals(True)
        self.auto.setChecked(bool(s["auto_profile"].get("enabled")))
        self.auto_ac.setCurrentText(s["auto_profile"].get("ac", "performance"))
        self.auto_bat.setCurrentText(s["auto_profile"].get("battery", "silent"))
        self.l_driver.setText("%s (%s), %d - %d MHz" % (cs["driver"] or "?", cs["pstate_status"] or "", cs["min_khz"] // 1000, cs["max_khz"] // 1000))
        self.gov.clear()
        self.gov.addItems(cs["governors"])
        self.gov.setCurrentText(cs["governor"])
        self.epp.clear()
        self.epp.addItems(cs["epps"])
        self.epp.setCurrentText(cs["epp"] or "")
        self.epp.setEnabled(bool(cs["epps"]) and cs["governor"] != "performance")
        self.ppd.clear()
        self.ppd.addItems(ppds or ["not running"])
        self.ppd.setEnabled(bool(ppds))
        if cur_ppd:
            self.ppd.setCurrentText(cur_ppd)
        self.turbo.setChecked(cs["no_turbo"] == 0 or cs["boost"] == 1)
        self.minp.setValue(cs["min_perf"] or 0)
        self.maxp.setValue(cs["max_perf"] or 100)
        self.minp.setEnabled(cs["min_perf"] is not None)
        self.maxp.setEnabled(cs["max_perf"] is not None)
        for w in (self.auto, self.auto_ac, self.auto_bat, self.gov, self.epp, self.ppd, self.turbo, self.minp, self.maxp):
            w.blockSignals(False)
        self.perf_labels()

    def shown(self):
        self.refresh()

    def on_tick(self, d):
        if not self.isVisible():
            return
        fr = (d.get("cpustate") or {}).get("freqs") or []
        mx = max(1, ((d.get("cpustate") or {}).get("max_khz") or 4500000) // 1000)
        self.bars.set([100.0 * f / mx for f in fr], [str(f) for f in fr])


class FansPage(Page):
    def __init__(self, win):
        super().__init__(win, "Fans", "Fan control goes through the embedded controller (qc71_laptop driver). "
                         "In curve mode the background service sets the speed every 2 seconds from the hottest "
                         "of CPU and GPU; from 92 °C the fans always run at full speed.")
        self.nodrv = label("", "warn", wrap=True)
        self.v.addWidget(self.nodrv)
        f, v = card("Mode")
        self.grp = QButtonGroup(self)
        row = QHBoxLayout()
        self.modes = {}
        for key, text, tip in (("auto", "Automatic", "The EC decides (factory behaviour)"),
                               ("boost", "Maximum", "Both fans at full speed"),
                               ("curve", "Custom curve", "Your curve below, applied by xmg-ccd")):
            b = QRadioButton(text)
            b.setToolTip(tip)
            self.grp.addButton(b)
            row.addWidget(b)
            self.modes[key] = b
            b.clicked.connect(lambda _, k=key: self.run(["fan-mode", k], "Fans: " + k))
        row.addStretch(1)
        v.addLayout(row)
        self.reduced = QCheckBox("Lower idle speed (25 % instead of 30 %)")
        self.always = QCheckBox("Keep fans always on")
        self.reduced.clicked.connect(lambda on: self.run(["fan-flag", "reduced_duty", "on" if on else "off"]))
        self.always.clicked.connect(lambda on: self.run(["fan-flag", "always_on", "on" if on else "off"]))
        v.addLayout(hrow(self.reduced, 20, self.always))
        self.v.addWidget(f)

        f, v = card("Curve")
        v.addWidget(label("Drag the points. Double-click adds a point, right-click removes one.", "muted"))
        self.curve = CurveEditor()
        v.addWidget(self.curve)
        save = QPushButton("Save curve")
        save.setObjectName("primary")
        reset = QPushButton("Reset")
        save.clicked.connect(self.save_curve)
        reset.clicked.connect(lambda: self.curve.set_points(hw.DEFAULTS["fan"]["curve"]))
        v.addLayout(hrow(save, reset))
        self.v.addWidget(f)

        f, v = card("Now")
        self.now = label("", wrap=True)
        v.addWidget(self.now)
        self.v.addWidget(f)
        self.finish()
        self.refresh()

    def save_curve(self):
        self.run(["fan-curve", json.dumps(self.curve.pts)], "Fan curve saved")

    def refresh(self):
        s = hw.load_settings()
        q = hw.qc71()
        ok = bool(q.get("pwm"))
        self.nodrv.setText("" if ok else "The qc71_laptop driver is not loaded, so fan control is off. "
                           "See BIOS and drivers.")
        self.nodrv.setVisible(not ok)
        for k, b in self.modes.items():
            b.setEnabled(ok)
            b.setChecked(s["fan"].get("mode", "auto") == k)
        self.reduced.setEnabled(q.get("fan_reduced_duty_cycle") is not None)
        self.always.setEnabled(q.get("fan_always_on") is not None)
        self.reduced.setChecked(bool(q.get("fan_reduced_duty_cycle")))
        self.always.setChecked(bool(q.get("fan_always_on")))
        self.curve.set_points(s["fan"].get("curve") or hw.DEFAULTS["fan"]["curve"])

    def shown(self):
        self.refresh()

    def on_tick(self, d):
        if not self.isVisible():
            return
        t = d.get("temps", {})
        temps = [v for v in (t.get("ec_cpu"), t.get("ec_gpu"), t.get("cpu")) if v]
        if temps:
            self.curve.set_now(max(temps))
        fans = d.get("fans") or []
        pwm = (d.get("qc71") or {}).get("pwm")
        duty = ""
        if pwm:
            vals = [hw.rd_int(p) for p in hw.g(pwm + "/pwm[0-9]")]
            duty = "  |  duty " + ", ".join("%d %%" % round(100 * x / 255.0) for x in vals if x is not None)
        self.now.setText("CPU fan %s rpm, GPU fan %s rpm  |  CPU %s, GPU side %s%s" % (
            fans[0] if fans else "–", fans[1] if len(fans) > 1 else "–", fmt_t(t.get("ec_cpu") or t.get("cpu")),
            fmt_t(t.get("ec_gpu")), duty))


class KeyboardPage(Page):
    def __init__(self, win):
        super().__init__(win, "Keyboard", "Per-key RGB through the ITE 8291 controller. The background service "
                         "drives the keyboard, so animated effects keep running after you close this window. "
                         "Keep after restart makes the choice permanent.")
        self.status = label("", "muted", wrap=True)
        self.v.addWidget(self.status)
        top = QHBoxLayout()
        top.setSpacing(12)
        f, v = card("Profiles")
        self.plist = QListWidget()
        self.plist.setMinimumWidth(210)
        self.plist.setMinimumHeight(420)
        self.plist.itemClicked.connect(self.load_profile)
        v.addWidget(self.plist)
        b_save = QPushButton("Save as profile…")
        b_del = QPushButton("Delete")
        b_save.clicked.connect(self.save_profile)
        b_del.clicked.connect(self.del_profile)
        v.addLayout(hrow(b_save, b_del))
        top.addWidget(f, 1)

        f, v = card()
        self.tabs = QTabWidget()
        # single colour
        w = QWidget()
        lv = QVBoxLayout(w)
        self.mono = Swatch()
        lv.addLayout(hrow(label("Colour"), self.mono))
        pal = QHBoxLayout()
        for rgb in ([141, 198, 63], [90, 255, 0], [0, 255, 0], [0, 255, 220], [110, 200, 255], [0, 40, 255],
                    [140, 50, 255], [255, 30, 150], [230, 10, 40], [255, 140, 0], [255, 190, 20],
                    [255, 190, 110], [255, 255, 255]):
            s = QPushButton()
            s.setFixedSize(28, 24)
            s.setStyleSheet("background: rgb(%d,%d,%d); border-radius: 5px; border: 1px solid %s;" % (tuple(rgb) + (C["line"],)))
            s.clicked.connect(lambda _, c=rgb: (self.mono.set(c), self.apply()))
            pal.addWidget(s)
        pal.addStretch(1)
        lv.addLayout(pal)
        lv.addStretch(1)
        self.tabs.addTab(w, "Single colour")
        # effects
        w = QWidget()
        gl = QGridLayout(w)
        self.eff = QComboBox()
        self.eff.addItems(list(kbd.EFFECTS))
        self.speed = slider(1, 10, 5)
        self.dir = QComboBox()
        self.dir.addItems(kbd.DIRECTIONS)
        self.multi = QCheckBox("Multicolour")
        self.ecol = Swatch()
        self.reactive = QCheckBox("React to key presses")
        gl.addWidget(label("Effect"), 0, 0)
        gl.addWidget(self.eff, 0, 1)
        gl.addWidget(label("Speed"), 1, 0)
        gl.addWidget(self.speed, 1, 1)
        gl.addWidget(label("Direction"), 2, 0)
        gl.addWidget(self.dir, 2, 1)
        gl.addWidget(label("Colour"), 3, 0)
        gl.addLayout(hrow(self.ecol, self.multi), 3, 1)
        gl.addWidget(self.reactive, 4, 1)
        gl.setColumnStretch(1, 1)
        gl.setRowStretch(5, 1)
        self.eff.currentTextChanged.connect(self.effect_props)
        self.tabs.addTab(w, "Hardware effects")
        # per key
        w = QWidget()
        lv = QVBoxLayout(w)
        self.grid = KeyGrid()
        self.grid.clicked.connect(self.grid_clicked)
        self.paint = Swatch()
        self.paint.picked.connect(lambda c: setattr(self.grid, "paint", c))
        self.base = Swatch((0, 0, 0))
        self.base.picked.connect(self.set_base)
        self.findkey = QPushButton("Find key")
        self.findkey.setCheckable(True)
        self.findkey.setToolTip("Click a cell to light only that key on the keyboard")
        self.findkey.toggled.connect(lambda on: setattr(self.grid, "pick_mode", on))
        clear = QPushButton("Clear keys")
        clear.clicked.connect(lambda: (self.grid.keys.clear(), self.grid.update()))
        lv.addLayout(hrow(label("Paint"), self.paint, 14, label("Background"), self.base, 14, self.findkey, clear))
        self.gend = Swatch((0, 90, 255))
        gl2 = [label("Gradient from paint to"), self.gend]
        for text, d in (("→", "right"), ("↑", "up"), ("↗", "diagonal")):
            b = QPushButton(text)
            b.setToolTip("Fill every key with a gradient")
            b.setFixedWidth(42)
            b.clicked.connect(lambda _, d=d: self.fill_gradient(d))
            gl2.append(b)
        rnd_b = QPushButton("Random colours")
        rnd_b.clicked.connect(self.fill_random)
        gl2 += [14, rnd_b]
        lv.addLayout(hrow(*gl2))
        lv.addWidget(self.grid)
        lv.addWidget(label("Left button paints, right button clears. Labels are approximate: the matrix is "
                           "16 × 6 positions, row 0 is the bottom row.", "muted", wrap=True))
        self.tabs.addTab(w, "Per key")
        # animated (software, streamed by the service)
        w = QWidget()
        gl = QGridLayout(w)
        self.an = QComboBox()
        for key, (title, _, _) in anim.EFFECTS.items():
            self.an.addItem(title, key)
        self.an_desc = label("", "muted", wrap=True)
        self.an_speed = slider(1, 10, 5)
        self.an_dir = QComboBox()
        self.an_dir.addItems(kbd.DIRECTIONS)
        self.an_a = Swatch()
        self.an_b = Swatch((0, 0, 0))
        self.an_rand = QCheckBox("Random colours")
        self.an_rand.setToolTip("The colours drift through the spectrum. Starlight, Ripple rings, Spectrum and "
                                "Rainbow wave: every key gets its own colour.")
        self.an_rand.toggled.connect(self.rand_toggled)
        gl.addWidget(label("Effect"), 0, 0)
        gl.addWidget(self.an, 0, 1)
        gl.addWidget(self.an_desc, 1, 1)
        gl.addWidget(label("Speed"), 2, 0)
        gl.addWidget(self.an_speed, 2, 1)
        gl.addWidget(label("Direction"), 3, 0)
        gl.addWidget(self.an_dir, 3, 1)
        gl.addWidget(label("Colours"), 4, 0)
        gl.addLayout(hrow(self.an_a, self.an_b, 10, self.an_rand), 4, 1)
        self.preview = KeyGrid()
        self.preview.readonly = True
        self.preview.setMinimumHeight(180)
        gl.addWidget(self.preview, 5, 0, 1, 2)
        gl.setColumnStretch(1, 1)
        self.an.currentIndexChanged.connect(self.anim_props)
        self.tabs.addTab(w, "Animated")
        self.t0 = time.monotonic()
        self.sens = anim.Sensors()
        self.ptimer = QTimer(self)
        self.ptimer.timeout.connect(self.preview_tick)
        self.ptimer.start(1000 // anim.FPS)
        v.addWidget(self.tabs)
        self.bright = slider(0, 50, 25)
        self.l_bright = label("25")
        self.bright.valueChanged.connect(lambda x: self.l_bright.setText(str(x)))
        v.addLayout(hrow(label("Brightness"), self.bright, self.l_bright, stretch=False))
        self.persist = QCheckBox("Keep after restart")
        self.persist.setChecked(True)
        apply = QPushButton("Apply")
        apply.setObjectName("primary")
        apply.clicked.connect(self.apply)
        off = QPushButton("Turn off")
        off.clicked.connect(lambda: self.apply({"mode": "off"}))
        v.addLayout(hrow(apply, off, 16, self.persist))
        top.addWidget(f, 3)
        self.v.addLayout(top)

        f, v = card("Keys and lightbar")
        self.fnlock = QCheckBox("Fn lock (F1-F12 send media/brightness keys)")
        self.superlock = QCheckBox("Disable the Super (Windows) key")
        self.fnlock.clicked.connect(lambda on: self.run(["qc71", "fn_lock", "on" if on else "off"]))
        self.superlock.clicked.connect(lambda on: self.run(["qc71", "super_key_lock", "on" if on else "off"]))
        v.addWidget(self.fnlock)
        v.addWidget(self.superlock)
        self.lb_box = QWidget()
        lb = QHBoxLayout(self.lb_box)
        lb.setContentsMargins(0, 0, 0, 0)
        self.lb_on = QCheckBox("Lightbar on")
        self.lb_rain = QCheckBox("Rainbow")
        self.lb_col = Swatch()
        self.lb_on.clicked.connect(lambda on: self.run(["lightbar", json.dumps({"on": on})]))
        self.lb_rain.clicked.connect(lambda on: self.run(["lightbar", json.dumps({"rainbow": on})]))
        self.lb_col.picked.connect(lambda c: self.run(["lightbar", json.dumps({"color": "".join(str(round(x * 9 / 255)) for x in c)})]))
        lb.addWidget(self.lb_on)
        lb.addWidget(self.lb_rain)
        lb.addWidget(label("Colour"))
        lb.addWidget(self.lb_col)
        lb.addStretch(1)
        v.addWidget(self.lb_box)
        self.v.addWidget(f)
        self.finish()
        self.effect_props(self.eff.currentText())
        self.anim_props()
        self.load_list()
        self.refresh()

    # profiles -----------------------------------------------------
    def user_profiles(self):
        try:
            with open(USER_KBD) as fh:
                d = json.load(fh)
                return d if isinstance(d, dict) else {}
        except (OSError, ValueError):
            return {}

    def header(self, text):
        it = QListWidgetItem(text)
        it.setFlags(Qt.ItemFlag.NoItemFlags)
        f = QFont(self.font())
        f.setBold(True)
        it.setFont(f)
        it.setForeground(QColor(C["green"]))
        self.plist.addItem(it)

    def load_list(self):
        self.plist.clear()
        for group, presets in kbd.PRESET_GROUPS:
            self.header(group)
            for n in presets:
                it = QListWidgetItem("   " + n)
                it.setData(Qt.ItemDataRole.UserRole, ("preset", n))
                self.plist.addItem(it)
        if self.user_profiles():
            self.header("Your profiles")
        for n in sorted(self.user_profiles()):
            it = QListWidgetItem("   ★ " + n)
            it.setData(Qt.ItemDataRole.UserRole, ("user", n))
            self.plist.addItem(it)

    def load_profile(self, item):
        data = item.data(Qt.ItemDataRole.UserRole)
        if not data:
            return
        kind, n = data
        p = kbd.PRESETS.get(n) if kind == "preset" else self.user_profiles().get(n)
        if not p:
            return
        self.show_profile(p)
        self.apply(p)

    def show_profile(self, p):
        m = p.get("mode")
        if "brightness" in p:
            self.bright.setValue(int(p["brightness"]))
        if m == "mono":
            self.tabs.setCurrentIndex(0)
            self.mono.set(p.get("rgb", [255, 255, 255]))
        elif m == "effect":
            self.tabs.setCurrentIndex(1)
            self.eff.setCurrentText(p.get("effect", "wave"))
            self.speed.setValue(int(p.get("speed", 5)))
            self.dir.setCurrentText(p.get("direction", "right"))
            self.multi.setChecked(not p.get("rgb"))
            if p.get("rgb"):
                self.ecol.set(p["rgb"])
            self.reactive.setChecked(bool(p.get("reactive")))
        elif m == "anim":
            self.tabs.setCurrentIndex(3)
            i = self.an.findData(p.get("anim"))
            if i >= 0:
                self.an.setCurrentIndex(i)
            self.an_speed.setValue(int(p.get("speed", 5)))
            self.an_dir.setCurrentText(p.get("direction", "right"))
            if p.get("rgb"):
                self.an_a.set(p["rgb"])
            if p.get("rgb2"):
                self.an_b.set(p["rgb2"])
            self.an_rand.setChecked(bool(p.get("random")))
            self.rand_toggled(self.an_rand.isChecked())
        elif m == "perkey":
            self.tabs.setCurrentIndex(2)
            self.grid.keys = dict(p.get("keys") or {})
            self.set_base(p.get("base", [0, 0, 0]))
            self.base.set(self.grid.base)

    def current(self):
        i = self.tabs.currentIndex()
        b = self.bright.value()
        if i == 0:
            return {"mode": "mono", "rgb": self.mono.rgb, "brightness": b}
        if i == 1:
            e = self.eff.currentText()
            props = kbd.EFFECTS[e]
            p = {"mode": "effect", "effect": e, "brightness": b}
            if "speed" in props:
                p["speed"] = self.speed.value()
            if "direction" in props:
                p["direction"] = self.dir.currentText()
            if "color" in props and not self.multi.isChecked():
                p["rgb"] = self.ecol.rgb
            if "reactive" in props and self.reactive.isChecked():
                p["reactive"] = True
            return p
        if i == 3:
            name = self.an.currentData()
            props = anim.EFFECTS[name][2]
            p = {"mode": "anim", "anim": name, "brightness": b}
            if "speed" in props:
                p["speed"] = self.an_speed.value()
            if "direction" in props:
                p["direction"] = self.an_dir.currentText()
            if "rgb" in props:
                p["rgb"] = list(self.an_a.rgb)
            if "rgb2" in props:
                p["rgb2"] = list(self.an_b.rgb)
            if "random" in props:
                p["random"] = self.an_rand.isChecked()
            return p
        return {"mode": "perkey", "brightness": b, "base": list(self.grid.base), "keys": dict(self.grid.keys)}

    def save_profile(self):
        n, ok = QInputDialog.getText(self, "Save profile", "Name:")
        n = (n or "").strip()
        if not ok or not n:
            return
        d = self.user_profiles()
        d[n] = self.current()
        os.makedirs(CFG, exist_ok=True)
        with open(USER_KBD, "w") as fh:
            json.dump(d, fh, indent=1)
        self.load_list()
        self.win.toast("Saved profile " + n)

    def del_profile(self):
        it = self.plist.currentItem()
        if not it or it.data(Qt.ItemDataRole.UserRole)[0] != "user":
            self.win.toast("Only your own profiles (★) can be deleted")
            return
        d = self.user_profiles()
        d.pop(it.data(Qt.ItemDataRole.UserRole)[1], None)
        with open(USER_KBD, "w") as fh:
            json.dump(d, fh, indent=1)
        self.load_list()

    # actions ------------------------------------------------------
    def effect_props(self, e):
        props = kbd.EFFECTS.get(e, ())
        self.speed.setEnabled("speed" in props)
        self.dir.setEnabled("direction" in props)
        self.ecol.setEnabled("color" in props)
        self.multi.setEnabled("color" in props)
        self.reactive.setEnabled("reactive" in props)

    def anim_props(self, *_):
        name = self.an.currentData()
        title, desc, props = anim.EFFECTS[name]
        self.an_desc.setText(desc)
        d = anim.DEFAULTS.get(name, {})
        for w, key in ((self.an_speed, "speed"), (self.an_dir, "direction"), (self.an_a, "rgb"),
                       (self.an_b, "rgb2"), (self.an_rand, "random")):
            w.setEnabled(key in props)
        if "rgb" in d:
            self.an_a.set(d["rgb"])
        if "rgb2" in d:
            self.an_b.set(d["rgb2"])
        self.an_rand.setChecked(bool(d.get("random")))
        self.rand_toggled(self.an_rand.isChecked())
        if "speed" in d:
            self.an_speed.setValue(d["speed"])

    def rand_toggled(self, on):
        """random replaces the chosen colours (Starlight keeps its background colour)"""
        props = anim.EFFECTS[self.an.currentData()][2]
        keeps_bg = self.an.currentData() in ("starlight", "rings")
        self.an_a.setEnabled("rgb" in props and not on)
        self.an_b.setEnabled("rgb2" in props and (not on or keeps_bg))

    def preview_tick(self):
        if not self.isVisible() or self.tabs.currentIndex() != 3:
            return
        self.preview.show_frame(anim.render(self.current(), time.monotonic() - self.t0, self.sens.get()))

    def fill_gradient(self, direction):
        self.grid.keys = anim.gradient(self.paint.rgb, self.gend.rgb, direction)
        self.grid.update()

    def fill_random(self):
        self.grid.keys = anim.random_palette(int(time.time()))
        self.grid.update()

    def set_base(self, c):
        self.grid.base = list(c)
        self.grid.update()

    def grid_clicked(self, r, c):
        if r < 0:
            return
        if self.grid.pick_mode:
            self.send({"mode": "perkey", "brightness": max(20, self.bright.value()), "base": [0, 0, 0],
                       "keys": {"%d,%d" % (r, c): [255, 255, 255]}}, keep=False,
                      msg="Lit row %d, column %d (%s)" % (r, c, kbd.LAYOUT[r][c]))

    @staticmethod
    def service_running():
        return hw.run(["systemctl", "is-active", "--quiet", "xmg-ccd.service"], timeout=5)[0] == 0

    def send(self, p, keep, msg):
        """the xmg-ccd service owns the keyboard: hand it the profile (kept or only shown now)"""
        self.run(["keyboard-save" if keep else "keyboard-run", json.dumps(p)], msg)

    def apply(self, profile=None):
        p = profile or self.current()
        keep = self.persist.isChecked()
        name = anim.EFFECTS[p["anim"]][0] if p.get("mode") == "anim" else p.get("mode")
        log.info("keyboard: apply %s (keep=%s)", name, keep)
        if self.service_running():
            self.send(p, keep, "Keyboard: %s%s" % (name, "" if keep else " (until restart)"))
            return
        if p.get("mode") == "anim":
            self.win.toast("Animated effects run in the xmg-ccd service, which is not running: "
                           "sudo systemctl enable --now xmg-ccd", True)
            return

        def work():
            try:
                kbd.apply(p, save=keep)
                return 0, ""
            except kbd.KbdError as e:
                return 1, str(e)

        def done(rc, out):
            if rc:
                self.win.toast("Keyboard: " + out, error=True)
                return
            self.win.toast("Keyboard lighting applied (service not running)")
            if keep:
                self.run(["keyboard-save", json.dumps(p)])
        background(work, done)

    def refresh(self):
        ok, why = kbd.available()
        ite = hw.ite_keyboard()
        if ok:
            self.status.setText("Controller: ITE 8291 (%s:%s, USB %s)" % (ite["vendor"], ite["product"], ite["id"]) if ite
                                else "Controller: ITE 8291")
            self.status.setObjectName("muted")
        else:
            self.status.setText("Keyboard lighting is not available: %s." % why)
            self.status.setObjectName("warn")
        self.status.style().unpolish(self.status)
        self.status.style().polish(self.status)
        q = hw.qc71()
        self.fnlock.setEnabled(q.get("fn_lock") is not None)
        self.superlock.setEnabled(q.get("super_key_lock") is not None)
        self.fnlock.setChecked(bool(q.get("fn_lock")))
        self.superlock.setChecked(bool(q.get("super_key_lock")))
        lbs = q.get("lightbar")
        self.lb_box.setVisible(bool(lbs))
        if lbs:
            self.lb_on.setChecked(lbs["on"])
            self.lb_rain.setChecked(lbs["rainbow"])
            try:
                self.lb_col.set([int(ch) * 255 // 9 for ch in lbs["color"][:3]])
            except ValueError:
                pass
        s = hw.load_settings()
        live = None
        try:
            with open("/run/xmg-control-center/keyboard.json") as fh:
                live = json.load(fh)
        except (OSError, ValueError):
            live = s.get("keyboard")
        if live and not (live.get("mode") == "perkey" and len(live.get("keys") or {}) == 1):
            self.show_profile(live)

    def shown(self):
        self.refresh()


class BatteryPage(Page):
    def __init__(self, win):
        super().__init__(win, "Battery", "Keeping a laptop that is mostly plugged in at 60-80 % slows down wear. "
                         "The limit is stored in the embedded controller.")
        row = QHBoxLayout()
        row.setSpacing(12)
        self.g_cap = Gauge("Charge", "%", 100, 101, 101)
        self.g_health = Gauge("Health", "% of design", 100, 101, 101)
        self.g_watts = Gauge("Power", "W", 100, 60, 90, "%.1f")
        for gw in (self.g_cap, self.g_health, self.g_watts):
            f, v = card()
            v.addWidget(gw)
            row.addWidget(f)
        self.v.addLayout(row)
        f, v = card("Details")
        self.details = QGridLayout()
        self.details.setHorizontalSpacing(18)
        v.addLayout(self.details)
        self.v.addWidget(f)
        f, v = card("Charge limit")
        self.limit = slider(40, 100, 100, 5)
        self.l_limit = label("", "big")
        self.limit.valueChanged.connect(lambda x: self.l_limit.setText("%d %%" % x))
        self.limit.sliderReleased.connect(self.save_limit)
        presets = QHBoxLayout()
        for n, t in ((60, "60 % - always plugged in"), (80, "80 % - mostly plugged in"), (100, "100 % - full")):
            b = QPushButton(t)
            b.clicked.connect(lambda _, n=n: (self.limit.setValue(n), self.save_limit()))
            presets.addWidget(b)
        presets.addStretch(1)
        v.addLayout(hrow(self.limit, self.l_limit, stretch=False))
        v.addLayout(presets)
        self.l_limit_note = label("", "warn", wrap=True)
        v.addWidget(self.l_limit_note)
        self.v.addWidget(f)
        self.finish()
        self.refresh()

    def save_limit(self):
        self.run(["charge-limit", self.limit.value()], "Charge limit %d %%" % self.limit.value())

    def refresh(self):
        b = hw.battery()
        self.limit.blockSignals(True)
        if b and b.get("limit") is not None:
            self.limit.setValue(b["limit"])
            self.limit.setEnabled(True)
            self.l_limit_note.setText("")
        else:
            self.limit.setEnabled(False)
            self.l_limit_note.setText("Needs the qc71_laptop driver (see BIOS and drivers).")
        self.limit.blockSignals(False)
        self.l_limit.setText("%d %%" % self.limit.value())

    def shown(self):
        self.refresh()

    def on_tick(self, d):
        if not self.isVisible():
            return
        b = d.get("bat")
        if not b:
            return
        try:
            self.g_cap.set(float(b.get("capacity") or 0), (b.get("status") or "").lower())
        except ValueError:
            pass
        self.g_health.set(b.get("health"), "%.1f of %.1f Wh" % (b["wh_full"], b["wh_design"]) if b.get("wh_design") else "")
        hrs = b.get("hours")
        self.g_watts.set(b.get("watts"), ("%dh %02dmin %s" % (int(hrs), int(hrs * 60) % 60,
                                                             "left" if b.get("status") == "Discharging" else "to limit")) if hrs else "")
        rows = [("Status", "%s, %s" % (b.get("status"), "adapter connected" if d.get("ac") else "on battery")),
                ("Energy now", "%.1f Wh" % b["wh_now"] if b.get("wh_now") else "–"),
                ("Charge cycles", b.get("cycle_count") or "–"),
                ("Battery", " ".join(x for x in (b.get("manufacturer"), b.get("model_name"), b.get("technology")) if x)),
                ("Voltage", "%.2f V" % (int(b["voltage_now"]) / 1e6) if b.get("voltage_now") else "–")]
        while self.details.count():
            self.details.takeAt(0).widget().deleteLater()
        for i, (k, v) in enumerate(rows):
            self.details.addWidget(label(k, "muted"), i, 0)
            self.details.addWidget(label(str(v)), i, 1)
        self.details.setColumnStretch(1, 1)


def nm_split(line):
    """split an nmcli -t line on unescaped colons"""
    out, cur, esc = [], "", False
    for ch in line:
        if esc:
            cur += ch
            esc = False
        elif ch == "\\":
            esc = True
        elif ch == ":":
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return out


class WirelessPage(Page):
    def __init__(self, win):
        super().__init__(win, "Wireless")
        f, v = card("Wi-Fi")
        self.wifi_on = QCheckBox("Wi-Fi on")
        self.wifi_on.clicked.connect(lambda on: background(lambda: hw.run(["nmcli", "radio", "wifi", "on" if on else "off"]),
                                                           lambda rc, o: (self.refresh(), rc and self.win.toast(o, True))))
        self.wifi_ps = QCheckBox("Power saving (may add latency in games)")
        self.wifi_ps.clicked.connect(lambda on: self.run(["wifi-powersave", "on" if on else "off"]))
        self.l_conn = label("", "muted")
        scan = QPushButton("Scan")
        scan.clicked.connect(lambda: self.scan(True))
        v.addLayout(hrow(self.wifi_on, 20, self.wifi_ps, None, scan, stretch=False))
        v.addWidget(self.l_conn)
        self.nets = QTableWidget(0, 4)
        self.nets.setHorizontalHeaderLabels(["", "Network", "Signal", "Security"])
        self.nets.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        self.nets.verticalHeader().hide()
        self.nets.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.nets.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.nets.setMinimumHeight(220)
        v.addWidget(self.nets)
        b_conn = QPushButton("Connect")
        b_conn.setObjectName("primary")
        b_disc = QPushButton("Disconnect")
        b_more = QPushButton("Network settings")
        b_conn.clicked.connect(self.connect_wifi)
        b_disc.clicked.connect(self.disconnect_wifi)
        b_more.clicked.connect(lambda: self.open_kcm("kcm_networkmanagement"))
        v.addLayout(hrow(b_conn, b_disc, None, b_more, stretch=False))
        self.v.addWidget(f)

        f, v = card("Bluetooth")
        self.bt_on = QCheckBox("Bluetooth on")
        self.bt_on.clicked.connect(self.bt_power)
        b_pair = QPushButton("Pair a device…")
        b_pair.clicked.connect(lambda: self.open_kcm("kcm_bluetooth"))
        self.l_bt = label("", "muted")
        v.addLayout(hrow(self.bt_on, None, b_pair, stretch=False))
        v.addWidget(self.l_bt)
        self.bts = QTableWidget(0, 4)
        self.bts.setHorizontalHeaderLabels(["Device", "Address", "State", "Battery"])
        self.bts.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.bts.verticalHeader().hide()
        self.bts.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.bts.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.bts.setMinimumHeight(160)
        v.addWidget(self.bts)
        b_c = QPushButton("Connect")
        b_d = QPushButton("Disconnect")
        b_r = QPushButton("Remove")
        b_r.setObjectName("danger")
        b_c.clicked.connect(lambda: self.bt_cmd("connect"))
        b_d.clicked.connect(lambda: self.bt_cmd("disconnect"))
        b_r.clicked.connect(lambda: self.bt_cmd("remove"))
        v.addLayout(hrow(b_c, b_d, b_r))
        self.v.addWidget(f)
        self.finish()

    def open_kcm(self, kcm):
        for cmd in (["systemsettings", kcm], ["kcmshell6", kcm]):
            if shutil.which(cmd[0]):
                subprocess.Popen(cmd, start_new_session=True)
                return
        self.win.toast("System Settings not found", True)

    def shown(self):
        self.refresh()
        self.scan(False)

    def refresh(self):
        if not shutil.which("nmcli"):
            self.l_conn.setText("NetworkManager (nmcli) is not installed")
            return
        rc, out = hw.run(["nmcli", "-t", "-f", "WIFI", "general"])
        self.wifi_on.setChecked(out.strip() == "enabled")
        rc, out = hw.run(["nmcli", "-t", "-f", "DEVICE,TYPE,STATE,CONNECTION", "device"])
        conn = [nm_split(x) for x in out.splitlines() if ":wifi:" in x]
        if conn:
            dev, _, state, name = (conn[0] + ["", "", "", ""])[:4]
            self.wifi_dev = dev
            self.l_conn.setText("%s: %s%s" % (dev, state, (" to " + name) if name else ""))
            ps = hw.run(["iw", "dev", dev, "get", "power_save"])[1] if shutil.which("iw") else ""
            self.wifi_ps.setChecked("on" in ps.lower())
            self.wifi_ps.setEnabled(bool(shutil.which("iw")))
        self.bt_refresh()

    def scan(self, rescan):
        def work():
            return hw.run(["nmcli", "-t", "-f", "IN-USE,SSID,SIGNAL,SECURITY", "device", "wifi", "list",
                           "--rescan", "yes" if rescan else "auto"], timeout=40)

        def done(rc, out):
            seen = {}
            for ln in out.splitlines():
                f = nm_split(ln)
                if len(f) < 4 or not f[1]:
                    continue
                if f[1] not in seen or f[0] == "*":
                    seen[f[1]] = f
            rows = sorted(seen.values(), key=lambda x: (x[0] != "*", -int(x[2] or 0)))
            self.nets.setRowCount(len(rows))
            for i, (use, ssid, sig, sec) in enumerate(rows):
                for j, val in enumerate(("●" if use == "*" else "", ssid, sig + " %", sec or "open")):
                    it = QTableWidgetItem(val)
                    if use == "*":
                        it.setForeground(QColor(C["green_hi"]))
                    self.nets.setItem(i, j, it)
            self.nets.resizeColumnToContents(0)
        if shutil.which("nmcli"):
            background(work, done)

    def connect_wifi(self):
        r = self.nets.currentRow()
        if r < 0:
            return
        ssid, sec = self.nets.item(r, 1).text(), self.nets.item(r, 3).text()
        known = hw.run(["nmcli", "-t", "-f", "NAME", "connection", "show"])[1].splitlines()
        if ssid in [nm_split(k)[0] for k in known]:
            cmd = ["nmcli", "connection", "up", "id", ssid]
        else:
            cmd = ["nmcli", "device", "wifi", "connect", ssid]
            if sec != "open":
                pw, ok = QInputDialog.getText(self, "Connect to " + ssid, "Password:", QLineEdit.EchoMode.Password)
                if not ok:
                    return
                cmd += ["password", pw]
        log.info("wifi: %s", redact(cmd))
        self.win.toast("Connecting to %s…" % ssid)
        background(lambda: hw.run(cmd, timeout=60),
                   lambda rc, o: (self.win.toast(("Connected to " + ssid) if rc == 0 else o.strip(), rc != 0), self.shown()))

    def disconnect_wifi(self):
        dev = getattr(self, "wifi_dev", None)
        if dev:
            background(lambda: hw.run(["nmcli", "device", "disconnect", dev]), lambda rc, o: self.shown())

    # bluetooth
    def bt_refresh(self):
        rf = [r for r in hw.rfkill() if r["type"] == "bluetooth"]
        if not shutil.which("bluetoothctl"):
            self.l_bt.setText("bluez-utils (bluetoothctl) is not installed")
            return
        rc, out = hw.run(["bluetoothctl", "show"], timeout=5)
        powered = "Powered: yes" in out
        blocked = any(r["soft"] or r["hard"] for r in rf)
        self.bt_on.setChecked(powered and not blocked)
        self.l_bt.setText("Hardware switch is off" if any(r["hard"] for r in rf) else
                          ("No adapter / service not running (systemctl enable --now bluetooth)" if rc else ""))
        rc, out = hw.run(["bluetoothctl", "devices", "Paired"], timeout=5)
        if rc or not out.strip():
            rc, out = hw.run(["bluetoothctl", "paired-devices"], timeout=5)
        devs = [ln.split(" ", 2) for ln in out.splitlines() if ln.startswith("Device ")]
        self.bts.setRowCount(len(devs))
        for i, (_, mac, name) in enumerate(d + [""] * (3 - len(d)) for d in devs):
            info = hw.run(["bluetoothctl", "info", mac], timeout=5)[1]
            con = "Connected: yes" in info
            m = re.search(r"Battery Percentage:.*\((\d+)\)", info)
            for j, val in enumerate((name, mac, "connected" if con else "", (m.group(1) + " %") if m else "")):
                it = QTableWidgetItem(val)
                if con:
                    it.setForeground(QColor(C["green_hi"]))
                self.bts.setItem(i, j, it)

    def bt_power(self, on):
        def work():
            if on:
                hw.run(["rfkill", "unblock", "bluetooth"])
                return hw.run(["bluetoothctl", "power", "on"], timeout=10)
            r = hw.run(["bluetoothctl", "power", "off"], timeout=10)
            hw.run(["rfkill", "block", "bluetooth"])
            return r
        background(work, lambda rc, o: self.bt_refresh())

    def bt_cmd(self, what):
        r = self.bts.currentRow()
        if r < 0:
            return
        mac = self.bts.item(r, 1).text()
        if what == "remove" and QMessageBox.question(self, "Remove", "Forget %s?" % self.bts.item(r, 0).text()) != QMessageBox.StandardButton.Yes:
            return
        self.win.toast("Bluetooth: %s %s…" % (what, mac))
        background(lambda: hw.run(["bluetoothctl", what, mac], timeout=30),
                   lambda rc, o: (self.win.toast(o.strip().splitlines()[-1] if o.strip() else what, rc != 0), self.bt_refresh()))


class CameraPage(Page):
    def __init__(self, win):
        super().__init__(win, "Camera", "Turning the camera off removes it from the USB bus, so no program can use "
                         "it until you turn it on again. The choice is kept after restart.")
        f, v = card("Webcam")
        self.l_cam = label("", wrap=True)
        self.cam_on = QPushButton("Camera on")
        self.cam_on.setCheckable(True)
        self.cam_on.clicked.connect(lambda on: self.run(["camera", "on" if on else "off"],
                                                        "Camera " + ("on" if on else "off"), self.later))
        self.l_used = label("", "warn")
        v.addWidget(self.l_cam)
        v.addLayout(hrow(self.cam_on, self.l_used))
        self.v.addWidget(f)
        f, v = card("Image")
        self.ctrls = QGridLayout()
        self.ctrls.setHorizontalSpacing(14)
        v.addLayout(self.ctrls)
        b_reset = QPushButton("Reset to defaults")
        b_reset.clicked.connect(self.reset)
        b_view = QPushButton("Open camera app")
        b_view.clicked.connect(self.open_app)
        v.addLayout(hrow(b_reset, b_view))
        self.l_ctrl = label("", "muted", wrap=True)
        v.addWidget(self.l_ctrl)
        self.v.addWidget(f)
        self.finish()
        self.dev = None
        self.defaults = {}

    def later(self, *_):
        QTimer.singleShot(1500, self.refresh)

    def node(self):
        cams = hw.cameras()
        for vd in hw.g("/sys/class/video4linux/video*"):
            try:
                real = os.path.realpath(hw.P(vd + "/device"))
            except OSError:
                continue
            if hw.rd(vd + "/index", "0") != "0":
                continue
            for c in cams:
                if real.startswith(os.path.realpath(hw.P(c["path"]))):
                    return "/dev/" + vd.rsplit("/", 1)[1]
        return None

    def refresh(self):
        cams = hw.cameras()
        if not cams:
            self.l_cam.setText("No USB camera found.")
            self.cam_on.setEnabled(False)
            return
        c = cams[0]
        self.l_cam.setText("%s %s (USB %s:%s)" % (c["maker"], c["name"] or "camera", c["vendor"], c["product"]))
        self.cam_on.setChecked(c["authorized"])
        self.cam_on.setText("Camera on" if c["authorized"] else "Camera off")
        self.dev = self.node() if c["authorized"] else None
        self.l_used.setText("")
        if self.dev and shutil.which("fuser"):
            rc, out = hw.run(["fuser", self.dev], timeout=3)
            if out.strip():
                self.l_used.setText("in use right now")
        self.build_controls()

    def build_controls(self):
        while self.ctrls.count():
            w = self.ctrls.takeAt(0).widget()
            if w:
                w.deleteLater()
        if not self.dev:
            self.l_ctrl.setText("The camera is off." if hw.cameras() else "")
            return
        if not shutil.which("v4l2-ctl"):
            self.l_ctrl.setText("Install v4l-utils for image controls.")
            return
        rc, out = hw.run(["v4l2-ctl", "-d", self.dev, "--list-ctrls-menus"], timeout=5)
        self.l_ctrl.setText("" if rc == 0 else out.strip())
        row = 0
        cur = None
        for ln in out.splitlines():
            m = re.match(r"\s*(\w+)\s+0x[0-9a-f]+\s+\((\w+)\)\s*:\s*(.*)", ln)
            if m:
                name, typ, rest = m.groups()
                kv = dict(re.findall(r"(\w+)=(-?\d+)", rest))
                if "flags=inactive" in rest:
                    pass
                self.defaults[name] = kv.get("default")
                lab = label(name.replace("_", " ").capitalize())
                if typ == "int":
                    s = slider(int(kv.get("min", 0)), int(kv.get("max", 100)), int(kv.get("value", 0)), max(1, int(kv.get("step", 1))))
                    s.sliderReleased.connect(lambda n=name, w=s: self.setc(n, w.value()))
                    w = s
                elif typ == "bool":
                    w = QCheckBox()
                    w.setChecked(kv.get("value") == "1")
                    w.clicked.connect(lambda on, n=name: self.setc(n, 1 if on else 0))
                elif typ == "menu":
                    w = QComboBox()
                    cur = (name, w, int(kv.get("value", 0)))
                    w.activated.connect(lambda _, n=name, cb=w: self.setc(n, cb.currentData()))
                else:
                    continue
                if "inactive" in rest:
                    w.setEnabled(False)
                self.ctrls.addWidget(lab, row, 0)
                self.ctrls.addWidget(w, row, 1)
                row += 1
                continue
            mm = re.match(r"\s+(\d+):\s*(.+)", ln)
            if mm and cur:
                cur[1].addItem(mm.group(2), int(mm.group(1)))
                if int(mm.group(1)) == cur[2]:
                    cur[1].setCurrentIndex(cur[1].count() - 1)
        self.ctrls.setColumnStretch(1, 1)

    def setc(self, name, val):
        rc, out = hw.run(["v4l2-ctl", "-d", self.dev, "-c", "%s=%s" % (name, val)], timeout=5)
        if rc:
            self.win.toast(out.strip(), True)
        QTimer.singleShot(200, self.build_controls)   # auto modes enable/disable other controls

    def reset(self):
        if not self.dev:
            return
        for n, dv in self.defaults.items():
            if dv is not None:
                hw.run(["v4l2-ctl", "-d", self.dev, "-c", "%s=%s" % (n, dv)], timeout=5)
        self.build_controls()

    def open_app(self):
        for app in ("kamoso", "snapshot", "cheese", "guvcview", "qv4l2"):
            if shutil.which(app):
                subprocess.Popen([app], start_new_session=True)
                return
        self.win.toast("No camera app installed (try: sudo pacman -S kamoso)", True)

    def shown(self):
        self.refresh()


class BiosPage(Page):
    def __init__(self, win):
        super().__init__(win, "BIOS and drivers")
        f, v = card("Firmware")
        self.fw = QGridLayout()
        self.fw.setHorizontalSpacing(18)
        v.addLayout(self.fw)
        self.v.addWidget(f)

        f, v = card("Update or roll back the BIOS")
        v.addWidget(label(
            "XMG publishes BIOS updates for this board (Intel LAPQC71) as a package with a UEFI capsule "
            "(.cap) and a F7 file (.bio). Download it from XMG support for your exact model and keep the "
            "adapter connected the whole time.", wrap=True))
        self.l_rb = label("", "muted", wrap=True)
        v.addWidget(self.l_rb)
        b_backup = QPushButton("Back up current BIOS")
        b_backup.setToolTip("Reads the BIOS region with flashrom into ~/XMG-BIOS-backups (read only)")
        b_cap = QPushButton("Install capsule file…")
        b_cap.setObjectName("primary")
        b_fwupd = QPushButton("Check fwupd (LVFS)")
        b_down = QPushButton("Roll back with fwupd")
        b_backup.clicked.connect(self.backup)
        b_cap.clicked.connect(self.capsule)
        b_fwupd.clicked.connect(lambda: terminal("fwupdmgr refresh --force; fwupdmgr get-devices; fwupdmgr get-updates && fwupdmgr update"))
        b_down.clicked.connect(lambda: terminal("fwupdmgr get-devices; fwupdmgr downgrade"))
        v.addLayout(hrow(b_backup, b_cap, b_fwupd, b_down))
        v.addWidget(label(
            "Without the capsule route: copy the .bio file to a FAT32 USB stick, reboot, press F7 at the XMG/Intel "
            "logo and choose the file. Older .bio files can be flashed the same way unless the BIOS blocks the "
            "downgrade (security revision).", "muted", wrap=True))
        self.v.addWidget(f)

        f, v = card("Drivers and services")
        self.drv = QGridLayout()
        self.drv.setHorizontalSpacing(18)
        self.drv.setVerticalSpacing(8)
        v.addLayout(self.drv)
        self.svc_boot = QCheckBox("Start the background service (xmg-ccd) at boot")
        self.svc_boot.clicked.connect(lambda on: self.win.service("boot-on" if on else "boot-off"))
        b_svc_start = QPushButton("Start service")
        b_svc_start.clicked.connect(lambda: self.win.service("enable"))
        b_svc_restart = QPushButton("Restart service")
        b_svc_restart.clicked.connect(lambda: self.win.service("restart"))
        b_svc_stop = QPushButton("Stop service")
        b_svc_stop.setObjectName("danger")
        b_svc_stop.clicked.connect(lambda: self.win.service("disable"))
        v.addLayout(hrow(self.svc_boot, None, b_svc_start, b_svc_restart, b_svc_stop, stretch=False))
        b_load = QPushButton("Load EC driver")
        b_load.clicked.connect(lambda: self.run(["load-module"], "qc71_laptop loaded", self.refresh))
        b_restore = QPushButton("Re-apply saved settings")
        b_restore.clicked.connect(lambda: self.run(["restore"], "Settings applied"))
        b_upd = QPushButton("Update system")
        b_upd.clicked.connect(lambda: terminal("sudo pacman -Syu"))
        b_log = QPushButton("Service log")
        b_log.clicked.connect(lambda: terminal("journalctl -b -u xmg-ccd --no-pager | tail -n 60; "
                                               "echo; journalctl -k -b --no-pager | grep -i qc71 | tail -n 20"))
        v.addLayout(hrow(b_load, b_restore, b_upd, b_log))
        self.v.addWidget(f)

        f, v = card("Log and diagnostics")
        v.addWidget(label("Everything the app does and every error goes to a text file:", "muted"))
        lp = label(LOG_FILE)
        lp.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        v.addWidget(lp)
        b_open = QPushButton("Open log")
        b_open.setObjectName("primary")
        b_open.clicked.connect(open_log)
        b_rep = QPushButton("Add system report and open")
        b_rep.setToolTip("Appends USB, driver, service and journal details to the log, then opens it")
        b_rep.clicked.connect(lambda: (self.win.toast("Collecting the system report…"),
                                       background(system_report, lambda rc, o: open_log())))
        b_clear = QPushButton("Clear log")
        b_clear.clicked.connect(self.clear_log)
        self.dbg = QCheckBox("Detailed log (keyboard USB traffic)")
        self.dbg.setChecked(bool(app_cfg().get("debug")))
        self.dbg.toggled.connect(lambda on: (save_app_cfg(debug=on), set_debug(on),
                                             log.info("detailed log %s", "on" if on else "off")))
        v.addLayout(hrow(b_open, b_rep, b_clear, 16, self.dbg))
        self.v.addWidget(f)
        self.finish()
        self.refresh()

    def put(self, grid, rows):
        while grid.count():
            w = grid.takeAt(0).widget()
            if w:
                w.deleteLater()
        for i, (k, val, state) in enumerate(rows):
            grid.addWidget(label(k, "muted"), i, 0, Qt.AlignmentFlag.AlignTop)
            lv = label(val, state, wrap=True)
            lv.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
            grid.addWidget(lv, i, 1)
        grid.setColumnStretch(1, 1)

    def refresh(self):
        d = hw.dmi()
        build = hw.bios_build(d["bios_version"])
        es = hw.esrt()
        sysfw = [e for e in es if e["type"] == "system firmware"]
        sb = hw.secure_boot()
        rows = [("Board", "%s %s (%s)" % (d["board_vendor"], d["board_name"], d["board_version"]), None),
                ("BIOS", "%s, %s%s" % (d["bios_version"], d["bios_date"], "  -  build %04d" % build if build else ""), None),
                ("EC firmware", d["ec_firmware_release"] or "–", None),
                ("Secure Boot", {True: "on", False: "off", None: "unknown"}[sb], None)]
        if sysfw:
            e = sysfw[0]
            rows.append(("Capsule (ESRT)", "version %d, lowest accepted %d, last attempt: %s" % (
                e["version"], e["lowest"], e["last_attempt_status"] or "none"), None))
            self.l_rb.setText("This firmware accepts capsules from Linux. Rolling back is possible down to "
                              "capsule version %d; the firmware rejects anything older." % e["lowest"])
        else:
            rows.append(("Capsule (ESRT)", "not published - use the F7 method", "warn"))
            self.l_rb.setText("This firmware does not publish an ESRT table, so capsules cannot be staged from "
                              "Linux. Use the F7 method below.")
        self.put(self.fw, rows)

        ms = hw.module_state()
        kver = os.uname().release
        heads = os.path.exists("/usr/lib/modules/%s/build" % kver)
        ite = hw.ite_keyboard()
        okb, why = kbd.available()
        nv = hw.rd("/sys/module/nvidia/version")

        def svc(name):
            out = hw.run(["systemctl", "is-active", name], timeout=5)[1].strip()
            return out.splitlines()[0] if out else "unknown"
        active, enabled = service_state()
        self.svc_boot.blockSignals(True)
        self.svc_boot.setChecked(enabled == "enabled")
        self.svc_boot.blockSignals(False)
        rows = [
            ("EC driver qc71_laptop", {"loaded": "loaded - fans, charge limit, Fn lock, lightbar",
                                       "built": "installed but not loaded - press Load EC driver",
                                       "no-build": "DKMS sources present but not built for %s - install the kernel headers and run: sudo dkms autoinstall" % kver,
                                       "missing": "not installed - install the qc71-laptop-dkms package"}[ms],
             "ok" if ms == "loaded" else "bad"),
            ("Kernel headers", ("present for %s" % kver) if heads else "missing for %s (needed by DKMS)" % kver,
             "ok" if heads else "warn"),
            ("Keyboard controller", ("ITE 8291 %s:%s" % (ite["vendor"], ite["product"]) if ite else "not found") +
             ("" if okb else " - " + why), "ok" if okb else "warn"),
            ("NVIDIA driver", nv or "not loaded", "ok" if nv else "warn"),
            ("xmg-ccd service", "%s, %s at boot" % (active, enabled), "ok" if active == "active" else "bad"),
            ("power-profiles-daemon", svc("power-profiles-daemon.service"), None),
            ("fwupd", "installed" if shutil.which("fwupdmgr") else "not installed (sudo pacman -S fwupd)", None),
            ("flashrom", "installed" if shutil.which("flashrom") else "not installed (needed for BIOS backup)", None),
        ]
        self.put(self.drv, rows)

    def shown(self):
        self.refresh()

    def clear_log(self):
        for hd in logging.getLogger("xmgcc").handlers:
            if isinstance(hd, logging.handlers.RotatingFileHandler):
                hd.acquire()
                try:
                    hd.stream.seek(0)
                    hd.stream.truncate()
                finally:
                    hd.release()
        log.info("log cleared (XMG Control Center %s)", VERSION)
        self.win.toast("Log cleared")

    def backup(self):
        if QMessageBox.question(self, "Back up BIOS", "Read the BIOS flash with flashrom and save it to "
                                "~/XMG-BIOS-backups? This only reads, nothing is written. It asks for "
                                "the administrator password.") != QMessageBox.StandardButton.Yes:
            return
        self.win.toast("Reading the flash chip, this takes a minute…")
        self.run(["backup"], None, lambda rc, out: rc == 0 and QMessageBox.information(self, "Backup saved", out.strip()),
                 firmware=True)

    def capsule(self):
        path, _ = QFileDialog.getOpenFileName(self, "BIOS capsule", os.path.expanduser("~"), "UEFI capsule (*.cap *.bin);;All files (*)")
        if not path:
            return
        dlg = QDialog(self)
        dlg.setWindowTitle("Install BIOS capsule")
        lv = QVBoxLayout(dlg)
        lv.addWidget(label("<b>%s</b><br>Current BIOS: %s" % (os.path.basename(path), hw.dmi()["bios_version"])))
        lv.addWidget(label("The capsule is handed to fwupd and flashed by the firmware during the next restart. "
                           "Do not switch off or unplug during that restart. A failed flash can make the laptop "
                           "unbootable.", wrap=True))
        older = QCheckBox("This is an older version (roll back)")
        sure = QCheckBox("The adapter is connected and the capsule is for board LAPQC71B")
        lv.addWidget(older)
        lv.addWidget(sure)
        bb = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        bb.button(QDialogButtonBox.StandardButton.Ok).setText("Stage update")
        bb.button(QDialogButtonBox.StandardButton.Ok).setEnabled(False)
        sure.toggled.connect(bb.button(QDialogButtonBox.StandardButton.Ok).setEnabled)
        bb.accepted.connect(dlg.accept)
        bb.rejected.connect(dlg.reject)
        lv.addWidget(bb)
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return
        args = ["capsule", path] + (["--allow-older"] if older.isChecked() else [])
        self.run(args, None, lambda rc, out: QMessageBox.information(self, "BIOS", out.strip()[-1500:]) if rc == 0 else None,
                 firmware=True)

class LinuxPage(Page):
    NV_MODES = {"0x00": "off", "0x01": "coarse", "0x02": "fine-grained (on)", "0x03": "auto (Ampere and newer only)"}

    def __init__(self, win):
        super().__init__(win, "Linux integration", "Things the BIOS and the stock setup leave undone on Linux "
                         "for this laptop. Every change here can be undone from this page.")
        f, v = card("Hotkeys")
        self.hot = QCheckBox("Fn keyboard-light keys change the keyboard brightness, the performance button "
                             "cycles Silent, Balanced, Performance, Overboost")
        self.hot.clicked.connect(lambda on: self.run(["hotkeys", "on" if on else "off"], "Hotkeys " + ("on" if on else "off")))
        v.addWidget(self.hot)
        v.addWidget(label("The EC driver reports these keys, but nothing on Linux acts on them: KDE only knows "
                          "single-colour keyboard lights. The background service handles them instead.", "muted", wrap=True))
        self.v.addWidget(f)

        f, v = card("NVIDIA GPU power-off when idle")
        v.addWidget(label("The RTX 2070 is a Turing GPU: its driver only powers it off completely when told to "
                          "(NVreg_DynamicPowerManagement=0x02). This BIOS supports it (D3cold power resources on the "
                          "GPU slot). Saves several watts on battery. Needs a restart.", "muted", wrap=True))
        self.nv = label("", wrap=True)
        v.addWidget(self.nv)
        self.nv_on = QPushButton("Turn on")
        self.nv_on.setObjectName("primary")
        self.nv_off = QPushButton("Turn off")
        self.nv_on.clicked.connect(lambda: self.nvidia(True))
        self.nv_off.clicked.connect(lambda: self.nvidia(False))
        v.addLayout(hrow(self.nv_on, self.nv_off))
        self.v.addWidget(f)

        f, v = card("PCIe power saving (ASPM)")
        self.aspm_l = label("", wrap=True)
        self.aspm = QComboBox()
        self.aspm.activated.connect(lambda: self.run(["aspm", self.aspm.currentText()], "ASPM policy: " + self.aspm.currentText(),
                                                     lambda *_: self.refresh()))
        v.addWidget(self.aspm_l)
        v.addLayout(hrow(label("Policy"), self.aspm))
        v.addWidget(label("powersupersave saves the most (L1 substates on NVMe and Wi-Fi). If a device misbehaves, "
                          "go back to default.", "muted", wrap=True))
        self.v.addWidget(f)

        f, v = card("BIOS settings for Linux")
        v.addWidget(label("Read from the live BIOS (version 0158) - nothing is written. Hidden settings are changed "
                          "with setup_var.efi from a UEFI shell, no flashing; Load defaults in the BIOS undoes it.",
                          "muted", wrap=True))
        b_read = QPushButton("Read BIOS settings")
        b_read.clicked.connect(self.read_bios)
        v.addLayout(hrow(b_read))
        self.btab = QTableWidget(0, 4)
        self.btab.setHorizontalHeaderLabels(["Setting", "Now", "For Linux", ""])
        self.btab.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.btab.verticalHeader().hide()
        self.btab.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.btab.setMinimumHeight(330)
        self.btab.hide()
        v.addWidget(self.btab)
        self.howto = label("", wrap=True)
        self.howto.setTextFormat(Qt.TextFormat.RichText)
        self.howto.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        v.addWidget(self.howto)
        self.copy = QPushButton("Copy commands")
        self.copy.hide()
        self.copy.clicked.connect(lambda: (QApplication.clipboard().setText(self.cmds), self.win.toast("Copied")))
        v.addLayout(hrow(self.copy))
        self.cmds = ""

        f2, v2 = card("Kernel")
        self.kern = label("", wrap=True)
        v2.addWidget(self.kern)
        self.v.addWidget(f2)
        self.v.addWidget(f)
        self.finish()

    def shown(self):
        self.refresh()

    def refresh(self):
        s = hw.load_settings()
        self.hot.setChecked(bool(s.get("hotkeys", True)))
        n = hw.nvidia_pm()
        if not n["present"]:
            self.nv.setText("No NVIDIA GPU found.")
        else:
            mode = self.NV_MODES.get(n["param"], n["param"] or "driver not loaded")
            self.nv.setText("GPU now: %s  |  driver power mode: %s  |  set up by this app: %s%s" % (
                {"suspended": "powered off", "active": "on"}.get(n["runtime"], n["runtime"]), mode,
                "yes" if n["configured"] else "no",
                ("\nAlso set in: " + ", ".join(n["other_files"])) if n["other_files"] else ""))
        self.nv_on.setEnabled(n["present"] and not n["configured"])
        self.nv_off.setEnabled(n["configured"])
        a = hw.aspm()
        self.aspm.clear()
        self.aspm.addItems(a["choices"] or ["unavailable"])
        if a["policy"]:
            self.aspm.setCurrentText(a["policy"])
        self.aspm.setEnabled(a["os_control"])
        self.aspm_l.setText("Linux controls PCIe link power saving." if a["os_control"] else
                            "The BIOS keeps control of PCIe link power saving (Native ASPM is off), so Linux "
                            "cannot change it. Turn Native ASPM on (see BIOS settings below) to use this.")
        self.aspm_l.setObjectName("muted" if a["os_control"] else "warn")
        self.aspm_l.style().unpolish(self.aspm_l)
        self.aspm_l.style().polish(self.aspm_l)
        drm = hw.rd("/sys/module/nvidia_drm/parameters/modeset")
        self.kern.setText("Kernel %s  |  NVIDIA DRM modesetting: %s  |  sleep modes: %s  |  EC driver: %s" % (
            os.uname().release, {"Y": "on", "N": "off"}.get(drm, "driver not loaded"),
            hw.rd("/sys/power/mem_sleep", "?"), hw.module_state()))

    def nvidia(self, on):
        if on and QMessageBox.question(self, "NVIDIA power-off", "Turn on runtime power-off for the NVIDIA GPU? "
                                       "This writes a driver option and udev rules and rebuilds the initramfs "
                                       "(about a minute). It takes effect after a restart.") != QMessageBox.StandardButton.Yes:
            return
        self.win.toast("Setting up NVIDIA power management, rebuilding the initramfs…")
        self.run(["nvidia-rtd3", "on" if on else "off"], "NVIDIA power-off " + ("on" if on else "off") + " - restart to apply",
                 lambda *_: self.refresh())

    def read_bios(self):
        def done(rc, out):
            if rc:
                return
            try:
                rows = json.loads(out.strip().splitlines()[-1])
            except (ValueError, IndexError):
                self.win.toast("Could not read the BIOS settings", True)
                return
            self.btab.setRowCount(len(rows))
            change = []
            for i, r in enumerate(rows):
                vals = (r["name"], r["text"], r["rec_text"] or "your choice", "ok" if r["ok"] else "change")
                for j, val in enumerate(vals):
                    it = QTableWidgetItem(val)
                    it.setToolTip(r["why"])
                    if j == 3:
                        it.setForeground(QColor(C["green"] if r["ok"] else C["warn"]))
                    self.btab.setItem(i, j, it)
                if not r["ok"]:
                    change.append(r)
            self.btab.resizeColumnsToContents()
            self.btab.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
            self.btab.show()
            if not change:
                self.howto.setText("Everything is already set the way Linux works best.")
                self.copy.hide()
                return
            args = " ".join("Setup:0x%X%s=0x%X" % (r["offset"], "(%d)" % r["size"] if r["size"] > 1 else "",
                                                  r["recommended"]) for r in change)
            reads = " ".join("Setup:0x%X%s" % (r["offset"], "(%d)" % r["size"] if r["size"] > 1 else "") for r in change)
            self.cmds = "setup_var.efi %s\nsetup_var.efi -r %s" % (reads, args)
            self.howto.setText(
                "<b>To change %s:</b><br>"
                "1. Put <code>setup_var.efi</code> (github.com/datasone/setup_var.efi, Releases) in <code>/boot/EFI/tools/</code>.<br>"
                "2. Get a UEFI shell: <code>sudo pacman -S edk2-shell</code>, then "
                "<code>sudo cp /usr/share/edk2-shell/x64/Shell_Full.efi /boot/shellx64.efi</code> - systemd-boot "
                "then shows an <i>EFI Shell</i> entry.<br>"
                "3. In the shell type <code>fs0:</code> (try fs1: if the file isn't there), then first read the "
                "values to check they match the table:<br><code>\\EFI\\tools\\%s</code><br>"
                "4. Write them and restart:<br><code>\\EFI\\tools\\%s</code><br>"
                "If the laptop doesn't start afterwards, enter the BIOS and load the defaults."
                % (", ".join(r["name"] for r in change), self.cmds.splitlines()[0], self.cmds.splitlines()[1]))
            self.copy.show()
        self.run(["bios-read"], "BIOS settings read", done)


# ---------------------------------------------------------------- window
class Main(QMainWindow):
    PAGES = (("dashboard", "Dashboard", Dashboard), ("power", "Power and CPU", PowerPage), ("fans", "Fans", FansPage),
             ("keyboard", "Keyboard", KeyboardPage), ("battery", "Battery", BatteryPage),
             ("wireless", "Wireless", WirelessPage), ("camera", "Camera", CameraPage),
             ("linux", "Linux integration", LinuxPage), ("bios", "BIOS and drivers", BiosPage))

    def __init__(self, start=None):
        super().__init__()
        self.setWindowTitle("XMG Control Center")
        self.setWindowIcon(QIcon.fromTheme(APP, QIcon("/usr/share/icons/hicolor/scalable/apps/%s.svg" % APP)))
        self.resize(1280, 860)
        root = QWidget()
        root.setObjectName("root")
        h = QHBoxLayout(root)
        h.setContentsMargins(0, 0, 0, 0)
        h.setSpacing(0)
        side = QWidget()
        side.setObjectName("side")
        side.setFixedWidth(230)
        sv = QVBoxLayout(side)
        sv.setContentsMargins(0, 22, 0, 14)
        brand = label("XMG", "brand")
        brand.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sub = label("Control Center", "brandsub")
        sub.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sv.addWidget(brand)
        sv.addWidget(sub)
        sv.addSpacing(18)
        self.nav = QListWidget()
        self.nav.setObjectName("nav")
        self.nav.setIconSize(QSize(20, 20))
        sv.addWidget(self.nav, 1)
        d = hw.dmi()
        model = label("%s\n%s" % (d["product_name"] or "Laptop", d["board_name"]), "brandsub")
        model.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sv.addWidget(model)
        self.lang = QComboBox()
        for code, name in i18n.LANGUAGES:
            self.lang.addItem(name, code)
        self.lang.setCurrentIndex([c for c, _n in i18n.LANGUAGES].index(i18n.language()))
        self.lang.setToolTip("Language")
        self.lang.activated.connect(self.set_language)
        sv.addSpacing(6)
        sv.addLayout(hrow(None, self.lang, None, stretch=False))
        b_log = QPushButton("Open log")
        b_log.setToolTip(LOG_FILE)
        b_log.clicked.connect(open_log)
        sv.addSpacing(6)
        sv.addLayout(hrow(None, b_log, None, stretch=False))
        h.addWidget(side)
        right = QWidget()
        rv = QVBoxLayout(right)
        rv.setContentsMargins(0, 0, 0, 0)
        rv.setSpacing(0)
        self.banner = QFrame()
        self.banner.setObjectName("banner")
        self.banner.setStyleSheet("QFrame#banner { background: #2a2210; border-bottom: 1px solid #6b5418; }")
        bl = QHBoxLayout(self.banner)
        bl.setContentsMargins(20, 8, 20, 8)
        self.banner_text = label("", "warn", wrap=True)
        b_start = QPushButton("Start and enable at boot")
        b_start.setObjectName("primary")
        b_start.clicked.connect(lambda: self.service("enable"))
        b_why = QPushButton("Why?")
        b_why.clicked.connect(lambda: terminal("systemctl status xmg-ccd --no-pager; echo; "
                                               "journalctl -b -u xmg-ccd -n 40 --no-pager"))
        bl.addWidget(self.banner_text, 1)
        bl.addWidget(b_why)
        bl.addWidget(b_start)
        self.banner.hide()
        rv.addWidget(self.banner)
        self.stack = QStackedWidget()
        rv.addWidget(self.stack, 1)
        h.addWidget(right, 1)
        self.setCentralWidget(root)
        self.pages = []
        for key, title, cls in self.PAGES:
            pg = cls(self)
            self.pages.append((key, pg))
            self.stack.addWidget(pg)
            self.nav.addItem(QListWidgetItem(svg_icon(key), title))
        self.nav.currentRowChanged.connect(self.go)
        self.statusBar().showMessage("Ready")
        self.svc = ("unknown", "unknown")
        self.mon = Monitor()
        self.mon.tick.connect(self.on_tick)
        self.mon.start()
        keys = [k for k, _ in self.pages]
        self.nav.setCurrentRow(keys.index(start) if start in keys else 0)
        self.svc_timer = QTimer(self)
        self.svc_timer.timeout.connect(self.check_service)
        self.svc_timer.start(5000)
        QTimer.singleShot(300, self.check_service)

    def check_service(self):
        def done(rc, out):
            active, enabled = out.split("|", 1) if "|" in out else ("unknown", "unknown")
            self.svc = (active, enabled)
            if active == "active":
                self.banner.hide()
                return
            why = {"failed": "has failed", "activating": "keeps restarting"}.get(active, "is not running")
            self.banner_text.setText("The background service (xmg-ccd) %s%s. Animated keyboard effects, fan curves "
                                     "and restoring your settings at boot need it." %
                                     (why, "" if enabled == "enabled" else " and is not enabled at boot"))
            self.banner.show()
        background(lambda: (0, "|".join(service_state())), done)

    def service(self, action):
        msgs = {"enable": "Service started and enabled at boot", "disable": "Service stopped and disabled",
                "restart": "Service restarted", "boot-on": "Service starts at boot",
                "boot-off": "Service no longer starts at boot", "start": "Service started"}
        self.run_helper(["service", action], msgs.get(action), lambda rc, out: (self.check_service(),
                                                                               self.stack.currentWidget().shown()))

    def go(self, i):
        self.stack.setCurrentIndex(i)
        self.pages[i][1].shown()

    def set_language(self, i):
        """the chosen language is saved (~/.config/xmg-control-center/app.json); the window restarts in it"""
        code = self.lang.itemData(i)
        if code == i18n.language():
            return
        save_app_cfg(language=code)
        log.info("language: %s", code)
        self.toast("Language: %s - restarting" % self.lang.itemText(i))
        self.mon.running = False
        self.mon.wait(2000)
        QTimer.singleShot(300, lambda: os.execv(sys.executable, [sys.executable] + sys.argv))

    def on_tick(self, d):
        for _, pg in self.pages:
            pg.on_tick(d)

    def toast(self, msg, error=False):
        (log.warning if error else log.info)("status: %s", msg)
        self.statusBar().setStyleSheet("color: %s;" % (C["hot"] if error else C["green"]))
        self.statusBar().showMessage(msg, 8000)

    def run_helper(self, args, ok_msg=None, done=None, firmware=False):
        cmd = helper_cmd(args, firmware)
        if not ROOT and not shutil.which("pkexec"):
            self.toast("pkexec (polkit) is missing", True)
            return

        log.info("helper: %s", redact(cmd))

        def fin(rc, out):
            (log.info if rc == 0 else log.error)("helper exit %d: %s", rc, out.strip()[-2000:] or "-")
            if rc == 0:
                notes = [ln[6:] for ln in out.splitlines() if ln.startswith("note: ")]
                self.toast((ok_msg or "Done") + (" - " + "; ".join(notes) if notes else ""), bool(notes))
            elif rc in (126,):
                self.toast("Cancelled")
            elif rc == 127 and "pkexec" in " ".join(cmd[:1]):
                self.toast("Not authorized (no polkit agent running?)", True)
            else:
                self.toast(out.strip().splitlines()[-1] if out.strip() else "failed (%d)" % rc, True)
            if done:
                done(rc, out)
        background(lambda: hw.run(cmd, timeout=900), fin)

    def closeEvent(self, e):
        self.mon.running = False
        self.mon.wait(2000)
        super().closeEvent(e)


def main():
    args = sys.argv[1:]
    if args[:1] == ["--apply-keyboard"]:          # login: re-apply the saved keyboard profile
        setup_logging()
        s = hw.load_settings()
        if s.get("keyboard"):
            try:
                kbd.apply(s["keyboard"], save=False)
            except kbd.KbdError as e:
                print(e, file=sys.stderr)
        return
    setup_logging()
    d = hw.dmi()
    log.info("start: XMG Control Center %s, %s %s, board %s, BIOS %s, kernel %s, EC driver %s, ITE %s",
             VERSION, d["sys_vendor"], d["product_name"], d["board_name"], d["bios_version"],
             os.uname().release, hw.module_state(), "found" if hw.ite_keyboard() else "not found")
    i18n.set_language(app_cfg().get("language") or i18n.from_locale())
    i18n.install(globals())                          # the widgets translate their texts by themselves
    app = QApplication(sys.argv[:1])
    app.setApplicationName(APP)
    app.setDesktopFileName(APP)
    app.setStyle("Fusion")
    app.setStyleSheet(QSS)
    w = Main(args[0] if args else None)
    w.show()
    if os.environ.get("XMGCC_SCREENSHOT"):          # testing: save the window and quit
        page = os.environ.get("XMGCC_SCREENSHOT_PAGE")
        if page:
            w.nav.setCurrentRow([k for k, _ in w.pages].index(page))

        def shot():
            w.grab().save(os.environ["XMGCC_SCREENSHOT"])
            app.quit()
        QTimer.singleShot(int(os.environ.get("XMGCC_SCREENSHOT_DELAY", "4500")), shot)
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

