#!/usr/bin/env python3
# @NAME@ Control Center - system settings in one place (CachyOS, systemd)
#   Welcome | Services (systemd, firewall, AppArmor, remote access, Samba, DNS & PTR) |
#   Users & groups (+ desktop configuration: konsave, desktop of new users) | System (drivers / NVIDIA, kernels, boot loader, default shell, snapshots /
#   backup / recovery, boot check, file system check, memory & swap, USB security, hardening,
#   printing, hardware, CPU scheduler / sched-ext) | Install & update (updater, software, gaming set, mirrors, keyring, Flatpak) |
#   Info (about this OS)
#   "Show all modules" (switch under the search box): every module of every category on one page
# Normally runs as root (/usr/bin/@ID@-control-center asks for the password once, then
# /usr/lib/@ID@/cc-root starts it in the user's session with the user's KDE / Kvantum
# look); programs it opens (browser, Package Installer, terminal, Flatseal ...) run as the user.
# Changes go through /usr/lib/@ID@/cc-helper (run directly as root, or with pkexec when
# the app was started without root: CC_NO_ROOT=1).
import grp
import ipaddress
import json
import os
import pwd
import re
import shutil
import socket
import subprocess
import sys

from PyQt6.QtCore import QProcess, QProcessEnvironment, QSize, Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont, QIcon
from PyQt6.QtWidgets import (
    QAbstractItemView, QApplication, QCheckBox, QComboBox, QDialog, QDialogButtonBox, QFileDialog,
    QFormLayout, QFrame, QGridLayout, QGroupBox, QHBoxLayout, QHeaderView, QInputDialog,
    QLabel, QLineEdit, QListWidget, QListWidgetItem, QMainWindow, QMessageBox,
    QPlainTextEdit, QPushButton, QScrollArea, QSizePolicy, QSpinBox, QSplitter,
    QStackedWidget, QTableWidget, QTableWidgetItem, QTabWidget, QTextBrowser, QVBoxLayout,
    QWidget)

ID, NAME, URL = "@ID@", "@NAME@", "@URL@"
HELPER = "/usr/lib/%s/cc-helper" % ID
HELPER_RO = "/usr/lib/%s/cc-helper-read" % ID
CC_MARK = "# created by the %s Control Center" % NAME
LIVE = os.path.isdir("/run/archiso")
ICONS = "/usr/share/icons/hicolor/scalable/apps"
ROOT = os.geteuid() == 0
SESSION_VARS = ("DISPLAY", "XAUTHORITY", "WAYLAND_DISPLAY", "XDG_RUNTIME_DIR", "XDG_CURRENT_DESKTOP", "XDG_SESSION_TYPE",
                "DESKTOP_SESSION", "KDE_FULL_SESSION", "KDE_SESSION_VERSION", "QT_QPA_PLATFORMTHEME", "QT_STYLE_OVERRIDE",
                "LANG", "LANGUAGE", "LC_ALL", "DBUS_SESSION_BUS_ADDRESS", "XCURSOR_THEME", "XCURSOR_SIZE")


def cci(name):
    """the Control Center's own icons"""
    return "%s/%s-cc-%s.svg" % (ICONS, ID, name)


def _who():
    """the person using the app (root mode: the user who started it)"""
    u = os.environ.get("CC_USER") or os.environ.get("SUDO_USER")
    if not u and os.environ.get("PKEXEC_UID", "").isdigit():
        try:
            u = pwd.getpwuid(int(os.environ["PKEXEC_UID"])).pw_name
        except KeyError:
            u = None
    try:
        return pwd.getpwnam(u) if u else pwd.getpwuid(os.getuid())
    except KeyError:
        return pwd.getpwuid(os.getuid())


UPW = _who()
USER, UHOME = UPW.pw_name, UPW.pw_dir
UENV = {k[8:]: v for k, v in os.environ.items() if k.startswith("CC_UENV_")}    # set by cc-root
if ROOT and not UENV and os.environ.get("SUDO_USER"):                         # "sudo @ID@-control-center"
    UENV = {k: os.environ[k] for k in SESSION_VARS if k in os.environ}
DROP = ROOT and UPW.pw_uid != 0          # programs for the user are started as the user

TERMINALS = [["konsole", "-e"], ["gnome-terminal", "--"], ["kitty"], ["alacritty", "-e"], ["foot"],
             ["xfce4-terminal", "-x"], ["mate-terminal", "-x"], ["qterminal", "-e"], ["xterm", "-e"]]


# ============================================================ helpers
def sh(cmd, timeout=30, inp=None):
    """run a command, return (exit code, output)"""
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, input=inp)
        return p.returncode, (p.stdout or "") + (p.stderr if p.returncode else "")
    except Exception as e:                       # missing program, time-out ...
        return 127, str(e)


def out(cmd, timeout=30):
    return sh(cmd, timeout)[1].strip()


def have(prog):
    return shutil.which(prog) is not None


def ro(*args):
    """read-only root query (as root directly; otherwise cc-helper-read, no password)"""
    rc, o = sh(([HELPER] if ROOT else ["pkexec", HELPER_RO]) + list(args), timeout=60)
    return o if rc == 0 else ""


def user_env():
    e = {"HOME": UHOME, "USER": USER, "LOGNAME": USER, "SHELL": UPW.pw_shell,
         "PATH": "/usr/local/bin:/usr/bin:/bin:/usr/local/sbin:/usr/sbin"}
    e.update(UENV)
    e.setdefault("XDG_RUNTIME_DIR", "/run/user/%d" % UPW.pw_uid)
    if "DBUS_SESSION_BUS_ADDRESS" not in e and os.path.exists(e["XDG_RUNTIME_DIR"] + "/bus"):
        e["DBUS_SESSION_BUS_ADDRESS"] = "unix:path=%s/bus" % e["XDG_RUNTIME_DIR"]
    return e


def as_user(cmd):
    """start a program in the user's own session - never as root"""
    try:
        if DROP:
            return subprocess.Popen(["runuser", "-u", USER, "--"] + cmd, env=user_env(), cwd=UHOME,
                                    start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return subprocess.Popen(cmd, start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError:
        return None


def sh_user(cmd, timeout=60):
    """run a command as the user, return (exit code, output)"""
    try:
        if DROP:
            p = subprocess.run(["runuser", "-u", USER, "--"] + cmd, capture_output=True, text=True,
                               timeout=timeout, env=user_env(), cwd=UHOME)
        else:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout or "") + (p.stderr if p.returncode else "")
    except Exception as e:
        return 127, str(e)


def open_url(url):
    as_user(["xdg-open", url])


class Job(QThread):
    """runs a slow function (network, pacman) without freezing the window"""
    result = pyqtSignal(object)

    def __init__(self, parent, fn):
        super().__init__(parent)
        self.fn = fn

    def run(self):
        try:
            r = self.fn()
        except Exception as e:
            r = e
        self.result.emit(r)


def background(owner, fn, done):
    j = Job(owner, fn)
    j.result.connect(done)
    owner.__dict__.setdefault("_jobs", []).append(j)
    j.finished.connect(lambda: owner._jobs.remove(j) if j in owner._jobs else None)
    j.start()


def read_file(path):
    try:
        with open(path, errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def installed(pkg):
    return sh(["pacman", "-Q", pkg])[0] == 0


def icon(*names):
    for n in names:
        if n.startswith("/"):
            if os.path.exists(n):
                return QIcon(n)
            continue
        if QIcon.hasThemeIcon(n):
            return QIcon.fromTheme(n)
    return QIcon.fromTheme(names[-1])


def open_terminal(cmd):
    """a terminal window of the user running cmd"""
    for t in TERMINALS:
        if have(t[0]):
            as_user(t + cmd)
            return True
    return False


def launch(*cmds, root=False):
    """start the first program that exists: launch(["kcmshell6", "x"], ["y"]);
    root=True: as administrator (apps that need it: GRUB Customizer, firewall-config)"""
    for c in cmds:
        if have(c[0]):
            if root or not DROP:
                subprocess.Popen(c, start_new_session=True)
            else:
                as_user(c)
            return True
    return False


def table(headers, stretch=0):
    t = QTableWidget(0, len(headers))
    t.setHorizontalHeaderLabels(headers)
    t.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
    t.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
    t.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
    t.verticalHeader().setVisible(False)
    t.setAlternatingRowColors(True)
    h = t.horizontalHeader()
    for i in range(len(headers)):
        h.setSectionResizeMode(i, QHeaderView.ResizeMode.Stretch if i == stretch else QHeaderView.ResizeMode.ResizeToContents)
    return t


def fill(t, rows):
    t.setSortingEnabled(False)
    t.setRowCount(0)
    for r in rows:
        n = t.rowCount()
        t.insertRow(n)
        for c, v in enumerate(r):
            it = v if isinstance(v, QTableWidgetItem) else QTableWidgetItem(str(v))
            t.setItem(n, c, it)
    t.setSortingEnabled(True)


def selected(t, col=0):
    r = t.currentRow()
    if r < 0 or t.item(r, col) is None:
        return None
    return t.item(r, col).text()


def button(text, ico, slot, tip=None):
    b = QPushButton(icon(*ico) if isinstance(ico, (list, tuple)) else icon(ico), text)
    b.clicked.connect(slot)
    if tip:
        b.setToolTip(tip)
    return b


def hbox(*widgets, stretch_end=True):
    h = QHBoxLayout()
    for w in widgets:
        if w is None:
            h.addStretch(1)
        elif isinstance(w, QWidget):
            h.addWidget(w)
        else:
            h.addLayout(w)
    if stretch_end:
        h.addStretch(1)
    return h


def note(text):
    l = QLabel(text)
    l.setWordWrap(True)
    l.setTextFormat(Qt.TextFormat.RichText)
    l.setOpenExternalLinks(True)
    return l


# ============================================================ privileged actions
class RunDialog(QDialog):
    """runs "pkexec cc-helper ARGS" and shows what it prints"""

    def __init__(self, parent, title, args, stdin=None, auto_close=False, done=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.resize(760, 420)
        self.done_cb, self.auto_close = done, auto_close
        v = QVBoxLayout(self)
        self.status = QLabel("<b>%s</b> - %s" % (title, "working ..." if ROOT else "waiting for the administrator password ..."))
        v.addWidget(self.status)
        self.log = QPlainTextEdit()
        self.log.setReadOnly(True)
        self.log.setFont(QFont("monospace"))
        v.addWidget(self.log)
        self.bb = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        self.bb.rejected.connect(self.reject)
        self.bb.button(QDialogButtonBox.StandardButton.Close).setEnabled(False)
        v.addWidget(self.bb)
        self.p = QProcess(self)
        self.p.setProcessChannelMode(QProcess.ProcessChannelMode.MergedChannels)
        self.p.readyReadStandardOutput.connect(self.read)
        self.p.finished.connect(self.finished)
        self.p.errorOccurred.connect(lambda e: self.log.appendPlainText("could not start the helper (%s)" % e))
        if ROOT:
            self.p.start(HELPER, [str(a) for a in args])
        else:
            self.p.start("pkexec", [HELPER] + [str(a) for a in args])
        if stdin is not None:
            self.p.write((stdin + "\n").encode())
            self.p.closeWriteChannel()

    def read(self):
        t = bytes(self.p.readAllStandardOutput()).decode(errors="replace")
        self.status.setText("<b>%s</b> ..." % self.windowTitle())
        self.log.moveCursor(self.log.textCursor().MoveOperation.End)
        self.log.insertPlainText(t)
        self.log.ensureCursorVisible()

    def finished(self, rc, _status):
        self.bb.button(QDialogButtonBox.StandardButton.Close).setEnabled(True)
        if rc == 0:
            self.status.setText("<b>%s</b> - done" % self.windowTitle())
        elif rc in (126, 127) and not ROOT:
            self.status.setText("<b>%s</b> - cancelled (no administrator permission)" % self.windowTitle())
        else:
            self.status.setText("<b>%s</b> - <span style='color:#d9534f'>failed</span> (exit code %d)" % (self.windowTitle(), rc))
        if self.done_cb:
            self.done_cb()
        if rc == 0 and self.auto_close:
            self.accept()


def run(parent, title, *args, stdin=None, quick=False, done=None):
    """privileged action; quick actions close their window by themselves when they worked"""
    d = RunDialog(parent, title, args, stdin=stdin, auto_close=quick, done=done)
    d.exec()


# ============================================================ module base
class Module(QWidget):
    title, desc, icons = "", "", ("preferences-system",)

    def __init__(self, win):
        super().__init__()
        self.win = win
        self.v = QVBoxLayout(self)
        head = QHBoxLayout()
        ic = QLabel()
        ic.setPixmap(icon(*self.icons).pixmap(48, 48))
        head.addWidget(ic)
        t = QLabel("<span style='font-size:16pt;font-weight:600'>%s</span><br>%s" % (self.title, self.desc))
        t.setWordWrap(True)
        head.addWidget(t, 1)
        head.addWidget(button("Refresh", "view-refresh", self.refresh))
        self.v.addLayout(head)
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        self.v.addWidget(line)
        self.build()

    def build(self):
        pass

    def refresh(self):
        pass

    def act(self, title, *args, stdin=None, quick=True):
        run(self, title, *args, stdin=stdin, quick=quick, done=self.refresh)


# ============================================================ Services: systemd
def unit_name(n):
    return n if re.search(r"\.(service|timer|socket|target|path|mount)$", n) else n + ".service"


def svc_states():
    """service unit -> (state, enabled, description) from systemctl (no root needed)"""
    res = {}
    for line in out(["systemctl", "list-units", "--type=service", "--all", "--no-legend", "--no-pager", "--plain"]).splitlines():
        p = line.split(None, 4)
        if len(p) < 4 or not p[0].endswith(".service"):
            continue
        name, load, active, sub = p[:4]
        st = "failed" if active == "failed" else "running" if active == "active" else "stopped"
        res[name] = [st, "", p[4] if len(p) > 4 else ""]
    for line in out(["systemctl", "list-unit-files", "--type=service", "--no-legend", "--no-pager"]).splitlines():
        p = line.split()
        if len(p) >= 2 and p[0].endswith(".service"):
            res.setdefault(p[0], ["stopped", "", ""])[1] = p[1]
    return res


def unit_exists(n):
    if any(os.path.exists(d + unit_name(n)) for d in ("/etc/systemd/system/", "/usr/lib/systemd/system/", "/run/systemd/system/")):
        return True
    return sh(["systemctl", "cat", unit_name(n)])[0] == 0      # generated or template instances


class ServicesModule(Module):
    title, desc = "Services", "systemd services: start, stop, start at boot, create your own"
    icons = (cci("services"), "preferences-system-services", "system-run")

    def build(self):
        self.filter = QLineEdit()
        self.filter.setPlaceholderText("Filter services ...")
        self.filter.textChanged.connect(self.apply_filter)
        self.v.addWidget(self.filter)
        self.t = table(["Service", "State", "Starts at boot", "Unit file", "Description"], 4)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(
            button("Start", "media-playback-start", lambda: self.svc("svc-start")),
            button("Stop", "media-playback-stop", lambda: self.svc("svc-stop")),
            button("Restart", "view-refresh", lambda: self.svc("svc-restart")),
            button("Start at boot", "go-up", lambda: self.svc("svc-enable")),
            button("Don't start at boot", "go-down", lambda: self.svc("svc-disable")),
            None,
            button("New service ...", "list-add", self.create),
            button("Delete", "edit-delete", self.delete, "only services created here"),
            stretch_end=False))
        self.refresh()

    def refresh(self):
        rows = []
        for n, (st, en, dsc) in sorted(svc_states().items()):
            if n.endswith("@.service"):
                continue
            if CC_MARK in read_file("/etc/systemd/system/" + n):
                dsc = "(created here) " + dsc
            boot = "yes" if en in ("enabled", "enabled-runtime", "alias") else ""
            it = QTableWidgetItem(icon("emblem-success" if st == "running" else "emblem-error" if st == "failed" else "media-playback-stop"), st)
            rows.append([n[:-8], it, boot, en, dsc])
        fill(self.t, rows)
        self.apply_filter()

    def apply_filter(self):
        f = self.filter.text().lower()
        for r in range(self.t.rowCount()):
            txt = " ".join(self.t.item(r, c).text().lower() for c in range(self.t.columnCount()) if self.t.item(r, c))
            self.t.setRowHidden(r, bool(f) and f not in txt)

    def svc(self, cmd):
        n = selected(self.t)
        if n:
            self.act("%s %s" % (cmd.replace("svc-", "").title(), n), cmd, n)

    def create(self):
        d = QDialog(self)
        d.setWindowTitle("New systemd service")
        f = QFormLayout(d)
        name, typ, cmd, deps, logf, dsc = QLineEdit(), QComboBox(), QLineEdit(), QLineEdit(), QLineEdit(), QLineEdit()
        typ.addItems(["simple", "exec", "forking", "oneshot", "notify"])
        cmd.setPlaceholderText("/usr/bin/program --option")
        deps.setPlaceholderText("services it needs first, e.g.: network-online NetworkManager")
        logf.setPlaceholderText("/var/log/myservice.log (optional - the journal otherwise)")
        boot = QCheckBox("Start at boot")
        for lab, w in (("Name", name), ("Type", typ), ("Command", cmd), ("Starts after", deps),
                       ("Log file", logf), ("Description", dsc), ("", boot)):
            f.addRow(lab, w)
        f.addRow(note("<i>simple</i> / <i>exec</i>: systemd runs and supervises the program; <i>forking</i>: the program "
                      "forks itself into the background; <i>oneshot</i>: a command that runs once; <i>notify</i>: the "
                      "program tells systemd when it is ready. The unit file goes to <tt>/etc/systemd/system</tt>."))
        bb = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        bb.accepted.connect(d.accept)
        bb.rejected.connect(d.reject)
        f.addRow(bb)
        if d.exec() != QDialog.DialogCode.Accepted or not name.text().strip():
            return
        n = name.text().strip()
        self.act("Create service %s" % n, "svc-create", n, typ.currentText(), cmd.text().strip(),
                 deps.text().strip(), logf.text().strip(), dsc.text().strip(), quick=False)
        if boot.isChecked():
            self.act("Start %s at boot" % n, "svc-enable", n)

    def delete(self):
        n = selected(self.t)
        if n and QMessageBox.question(self, "Delete service", "Delete the service %s?" % n) == QMessageBox.StandardButton.Yes:
            self.act("Delete %s" % n, "svc-delete", n)


def service_box(parent, svc, label, extra=None):
    """small "service" group: state + start/stop/boot buttons"""
    g = QGroupBox(label)
    h = QHBoxLayout(g)
    st = QLabel()
    h.addWidget(st)
    h.addStretch(1)
    for text, ic, cmd in (("Start", "media-playback-start", "svc-start"), ("Stop", "media-playback-stop", "svc-stop"),
                          ("Start at boot", "go-up", "svc-enable"), ("Don't start at boot", "go-down", "svc-disable")):
        h.addWidget(button(text, ic, lambda _=False, c=cmd: parent.act("%s %s" % (c.replace("svc-", ""), svc), c, svc)))
    for w in (extra or []):
        h.addWidget(w)

    def update():
        u = unit_name(svc)
        if not unit_exists(svc):
            st.setText("<i>no systemd service %s</i>" % svc)
            return
        s = out(["systemctl", "is-active", u]).strip() or "inactive"
        e = out(["systemctl", "is-enabled", u]).strip()
        st.setText("Service <b>%s</b>: %s, %s" % (svc, "running" if s == "active" else s,
                                                    "starts at boot" if e.startswith("enabled") else "not started at boot"))
    g.update_state = update
    return g


# ============================================================ Services: firewall
class FirewallModule(Module):
    title, desc = "Firewall", "firewalld: allowed services and ports, default zone"
    icons = (cci("firewall"), "security-high", "firewall-config")

    def build(self):
        self.svcbox = service_box(self, "firewalld",
                                  "Firewall service",
                                  [button("Firewall settings app", "firewall-config", lambda: launch(["firewall-config"], root=True))])
        self.v.addWidget(self.svcbox)
        self.v.addLayout(hbox(button("Turn the firewall on (installs it when needed)", "security-high",
                                     lambda: self.act("Firewall on", "firewall-setup", "on", quick=False)),
                              button("Turn off", "security-low", lambda: self.act("Firewall off", "firewall-setup", "off"))))
        z = QHBoxLayout()
        z.addWidget(QLabel("Default zone:"))
        self.zone = QComboBox()
        z.addWidget(self.zone)
        z.addWidget(button("Set", "dialog-ok-apply", lambda: self.act("Default zone", "fw-zone", self.zone.currentText())))
        z.addStretch(1)
        self.v.addLayout(z)
        s = QSplitter()
        a = QWidget(); av = QVBoxLayout(a)
        av.addWidget(QLabel("<b>Allowed services</b>"))
        self.services = QListWidget(); av.addWidget(self.services)
        self.all = QComboBox(); self.all.setEditable(True)
        av.addLayout(hbox(self.all, button("Allow", "list-add", self.add_service),
                          button("Remove", "list-remove", self.del_service), stretch_end=False))
        b = QWidget(); bv = QVBoxLayout(b)
        bv.addWidget(QLabel("<b>Open ports</b>"))
        self.ports = QListWidget(); bv.addWidget(self.ports)
        self.port = QSpinBox(); self.port.setRange(1, 65535); self.port.setValue(8080)
        self.proto = QComboBox(); self.proto.addItems(["tcp", "udp"])
        bv.addLayout(hbox(self.port, self.proto, button("Open", "list-add", self.add_port),
                          button("Close", "list-remove", self.del_port), stretch_end=False))
        s.addWidget(a); s.addWidget(b)
        self.v.addWidget(s)
        self.v.addWidget(note("SSH, RDP and VNC are closed by default. KDE Connect is allowed."))
        self.refresh()

    def refresh(self):
        self.svcbox.update_state()
        info = dict(l.split("=", 1) for l in ro("fw-info").splitlines() if "=" in l)
        self.services.clear(); self.ports.clear()
        if info.get("installed") == "no":
            self.services.addItem("firewalld is not installed")
            return
        self.services.addItems(info.get("services", "").split())
        self.ports.addItems(info.get("ports", "").split())
        self.zone.clear(); self.zone.addItems(info.get("zones", "public").split())
        self.zone.setCurrentText(info.get("zone", "public"))
        self.all.clear(); self.all.addItems(info.get("all_services", "").split())

    def add_service(self):
        if self.all.currentText():
            self.act("Allow %s" % self.all.currentText(), "fw-add-service", self.all.currentText())

    def del_service(self):
        it = self.services.currentItem()
        if it:
            self.act("Remove %s" % it.text(), "fw-remove-service", it.text())

    def add_port(self):
        p = "%d/%s" % (self.port.value(), self.proto.currentText())
        self.act("Open port %s" % p, "fw-add-port", p)

    def del_port(self):
        it = self.ports.currentItem()
        if it:
            self.act("Close port %s" % it.text(), "fw-remove-port", it.text())


# ============================================================ Services: AppArmor
class AppArmorModule(Module):
    title, desc = "AppArmor", "Mandatory access control: profiles and their mode"
    icons = (cci("apparmor"), "security-medium", "security-high")

    def build(self):
        self.state = QLabel()
        self.v.addWidget(self.state)
        svc = "apparmor"
        self.svcbox = service_box(self, svc, "AppArmor service (loads the profiles at boot)")
        self.v.addWidget(self.svcbox)
        self.v.addLayout(hbox(button("Turn AppArmor on (installs it, kernel parameter; active after a reboot)", "security-high",
                                     lambda: self.act("AppArmor on", "apparmor-setup", "on", quick=False)),
                              button("Turn off", "security-low", lambda: self.act("AppArmor off", "apparmor-setup", "off", quick=False))))
        self.filter = QLineEdit(); self.filter.setPlaceholderText("Filter profiles ...")
        self.filter.textChanged.connect(self.apply_filter)
        self.v.addWidget(self.filter)
        self.t = table(["Profile", "Mode"], 0)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(
            button("Enforce", "security-high", lambda: self.mode("aa-enforce")),
            button("Complain (log only)", "security-medium", lambda: self.mode("aa-complain")),
            button("Disable", "security-low", lambda: self.mode("aa-disable"))))
        self.refresh()

    def refresh(self):
        self.svcbox.update_state()
        on = read_file("/sys/module/apparmor/parameters/enabled").strip() == "Y"
        cmd = read_file("/proc/cmdline")
        self.state.setText("AppArmor in the kernel: <b>%s</b>%s" % (
            "enabled" if on else "not enabled",
            "" if on or "apparmor" in cmd else " - the boot parameter <tt>lsm=...,apparmor,...</tt> is missing"))
        rows = []
        txt = ro("aa-status")
        try:
            data = json.loads(txt)
            rows = sorted(data.get("profiles", {}).items())
        except ValueError:
            for l in txt.splitlines():
                m = re.match(r"^\s+(\S.*)$", l)
                if m and not l.strip().endswith(":") and "(" not in l:
                    rows.append((m.group(1), ""))
        fill(self.t, [list(r) for r in rows])
        self.apply_filter()

    def apply_filter(self):
        f = self.filter.text().lower()
        for r in range(self.t.rowCount()):
            self.t.setRowHidden(r, bool(f) and f not in self.t.item(r, 0).text().lower())

    def mode(self, cmd):
        p = selected(self.t)
        if p:
            self.act("%s %s" % (cmd, p), cmd, p)


# ============================================================ Services: DNS & PTR
DNS_PRESETS = [("Automatic (from the network)", ""), ("Cloudflare", "1.1.1.1 1.0.0.1"),
               ("Quad9 (malware blocking)", "9.9.9.9 149.112.112.112"), ("Google", "8.8.8.8 8.8.4.4"),
               ("AdGuard (ad blocking)", "94.140.14.14 94.140.15.15"), ("OpenDNS", "208.67.222.222 208.67.220.220"),
               ("This computer (local dnsmasq)", "127.0.0.1"), ("Custom ...", None)]


class DNSModule(Module):
    title, desc = "DNS & PTR", "Name servers, lookups (forward and reverse / PTR), local host names and DNS records"
    icons = (cci("dns"), "network-server-database", "applications-internet")

    def build(self):
        tabs = QTabWidget()
        self.v.addWidget(tabs)
        # resolver
        w = QWidget(); f = QVBoxLayout(w)
        self.current = QLabel(); f.addWidget(self.current)
        self.cons = table(["Connection", "Type", "Device", "DNS servers"], 0)
        f.addWidget(self.cons)
        self.preset = QComboBox()
        for n, _ in DNS_PRESETS:
            self.preset.addItem(n)
        f.addLayout(hbox(QLabel("DNS for the selected connection:"), self.preset,
                         button("Apply", "dialog-ok-apply", self.set_dns)))
        tabs.addTab(w, icon("network-wired"), "Name servers")
        # lookup
        w = QWidget(); f = QVBoxLayout(w)
        self.q = QLineEdit(); self.q.setPlaceholderText("host name or IP address, e.g. archlinux.org or 1.1.1.1")
        self.q.returnPressed.connect(self.lookup)
        f.addLayout(hbox(self.q, button("Look up", "edit-find", self.lookup), stretch_end=False))
        self.res = QPlainTextEdit(); self.res.setReadOnly(True); self.res.setFont(QFont("monospace"))
        f.addWidget(self.res)
        tabs.addTab(w, icon("edit-find"), "Lookup / PTR")
        # /etc/hosts
        w = QWidget(); f = QVBoxLayout(w)
        f.addWidget(note("Names in <tt>/etc/hosts</tt> work in both directions on this computer: name to address "
                         "and address to name (reverse / PTR)."))
        self.hosts = table(["Address", "Names", "Added here"], 1)
        f.addWidget(self.hosts)
        self.h_ip, self.h_name = QLineEdit(), QLineEdit()
        self.h_ip.setPlaceholderText("192.168.1.10"); self.h_name.setPlaceholderText("server.lan server")
        f.addLayout(hbox(self.h_ip, self.h_name, button("Add", "list-add", self.add_host),
                         button("Remove", "list-remove", self.del_host), stretch_end=False))
        tabs.addTab(w, icon("text-x-generic"), "Hosts file")
        # dnsmasq records
        w = QWidget(); f = QVBoxLayout(w)
        f.addWidget(note("A small DNS server for your network (dnsmasq): A records (name &rarr; address) and PTR "
                         "records (address &rarr; name, reverse DNS)."))
        self.dmsvc = service_box(self, "dnsmasq", "DNS server (dnsmasq)",
                                 [button("Install dnsmasq", "download", lambda: self.act(
                                     "Install dnsmasq", "pkg-install", "dnsmasq", quick=False))])
        f.addWidget(self.dmsvc)
        self.recs = table(["Type", "Name / reverse name", "Value", "Line"], 1)
        self.recs.setColumnHidden(3, True)
        f.addWidget(self.recs)
        self.r_name, self.r_ip = QLineEdit(), QLineEdit()
        self.r_name.setPlaceholderText("host.example.lan"); self.r_ip.setPlaceholderText("192.168.1.20")
        self.r_ptr = QCheckBox("with PTR record"); self.r_ptr.setChecked(True)
        f.addLayout(hbox(self.r_name, self.r_ip, self.r_ptr, button("Add A record", "list-add", self.add_a),
                         button("Add PTR only", "list-add", self.add_ptr), button("Remove", "list-remove", self.del_rec),
                         stretch_end=False))
        tabs.addTab(w, icon("network-server-database", "network-server"), "Local DNS records")
        self.refresh()

    def refresh(self):
        ns = re.findall(r"^\s*nameserver\s+(\S+)", read_file("/etc/resolv.conf"), re.M)
        self.current.setText("Name servers in use: <b>%s</b>" % (", ".join(ns) or "none"))
        rows = []
        for l in out(["nmcli", "-t", "-f", "NAME,TYPE,DEVICE", "connection", "show"]).splitlines():
            parts = re.split(r"(?<!\\):", l)
            if len(parts) >= 3 and parts[1] not in ("loopback", "bridge"):
                name = parts[0].replace("\\:", ":")
                dns = out(["nmcli", "-g", "ipv4.dns", "connection", "show", name])
                rows.append([name, parts[1].split("-")[-1], parts[2], dns or "automatic"])
        fill(self.cons, rows)
        hr = []
        for l in read_file("/etc/hosts").splitlines():
            s = l.split("#")[0].split()
            if len(s) >= 2:
                hr.append([s[0], " ".join(s[1:]), "yes" if "# %s-cc" % ID in l else ""])
        fill(self.hosts, hr)
        self.dmsvc.update_state()
        rr = []
        for l in read_file("/etc/dnsmasq.d/%s-control-center.conf" % ID).splitlines():
            m = re.match(r"^address=/([^/]+)/(\S+)$", l)
            if m:
                rr.append(["A", m.group(1), m.group(2), l])
            m = re.match(r"^ptr-record=([^,]+),(\S+)$", l)
            if m:
                rr.append(["PTR", m.group(1), m.group(2), l])
        fill(self.recs, rr)

    def set_dns(self):
        con = selected(self.cons)
        if not con:
            return
        name, servers = DNS_PRESETS[self.preset.currentIndex()]
        if servers is None:
            servers, ok = QInputDialog.getText(self, "DNS servers", "Addresses, separated by spaces:")
            if not ok:
                return
        servers = servers.split()
        for a in servers:
            try:
                ipaddress.ip_address(a)
            except ValueError:
                QMessageBox.warning(self, "DNS", "Not an IP address: %s" % a)
                return
        v4 = " ".join(a for a in servers if ":" not in a)
        v6 = " ".join(a for a in servers if ":" in a)
        ign = "yes" if servers else "no"
        rc, _ = sh(["nmcli", "connection", "modify", con, "ipv4.dns", v4, "ipv4.ignore-auto-dns", ign,
                    "ipv6.dns", v6, "ipv6.ignore-auto-dns", ign])
        if rc == 0:
            sh(["nmcli", "connection", "up", con], timeout=60)
            self.refresh()
        else:   # system connection that needs administrator rights
            self.act("DNS of %s" % con, "nm-dns", con, *servers)

    def lookup(self):
        q = self.q.text().strip()
        if not q:
            return
        lines = []
        try:
            ipaddress.ip_address(q)
            try:
                name, aliases, _ = socket.gethostbyaddr(q)
                lines.append("PTR (reverse): %s -> %s %s" % (q, name, " ".join(aliases)))
            except OSError as e:
                lines.append("PTR (reverse): %s -> no name (%s)" % (q, e))
            rev = ipaddress.ip_address(q).reverse_pointer
            lines.append("reverse zone name: %s" % rev)
        except ValueError:
            try:
                addrs = sorted({a[4][0] for a in socket.getaddrinfo(q, None)})
                lines.append("A / AAAA: %s -> %s" % (q, ", ".join(addrs)))
                for a in addrs:
                    try:
                        lines.append("  PTR of %s -> %s" % (a, socket.gethostbyaddr(a)[0]))
                    except OSError:
                        lines.append("  PTR of %s -> (none)" % a)
            except OSError as e:
                lines.append("%s: not found (%s)" % (q, e))
        for tool in (["dig", "+noall", "+answer"], ["host"]):
            if have(tool[0]):
                try:
                    ipaddress.ip_address(q)
                    arg = ["-x", q] if tool[0] == "dig" else [q]
                except ValueError:
                    arg = [q]
                lines += ["", "$ %s" % " ".join(tool + arg), out(tool + arg)]
                break
        self.res.setPlainText("\n".join(lines))

    def add_host(self):
        if self.h_ip.text().strip() and self.h_name.text().strip():
            self.act("Add host", "hosts-add", self.h_ip.text().strip(), *self.h_name.text().split())

    def del_host(self):
        r = self.hosts.currentRow()
        if r >= 0:
            ip, names = self.hosts.item(r, 0).text(), self.hosts.item(r, 1).text().split()
            self.act("Remove %s" % " ".join(names), "hosts-remove", ip, *names)

    def add_a(self):
        n, ip = self.r_name.text().strip(), self.r_ip.text().strip()
        if n and ip:
            self.act("A record %s" % n, "dns-add-a", n, ip)
            if self.r_ptr.isChecked():
                self.act("PTR record %s" % ip, "dns-add-ptr", ip, n)

    def add_ptr(self):
        n, ip = self.r_name.text().strip(), self.r_ip.text().strip()
        if n and ip:
            self.act("PTR record %s" % ip, "dns-add-ptr", ip, n)

    def del_rec(self):
        r = self.recs.currentRow()
        if r >= 0:
            self.act("Remove record", "dns-remove", self.recs.item(r, 3).text())


# ============================================================ Users
def login_shells():
    s = [l.strip() for l in read_file("/etc/shells").splitlines() if l.strip().startswith("/")]
    return [x for x in dict.fromkeys(s) if os.path.exists(x)] or ["/bin/bash"]


class UsersModule(Module):
    title, desc = "Users", "Add, change and delete user accounts, administrators, passwords"
    icons = (cci("users"), "system-users", "user-identity")

    def build(self):
        self.t = table(["User", "Full name", "UID", "Administrator", "Shell", "Status", "Groups"], 6)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(
            button("Add ...", "list-add-user", self.add), button("Change ...", "document-edit", self.edit),
            button("Password ...", "dialog-password", self.passwd), button("Groups ...", "system-users", self.groups),
            button("Lock", "object-locked", lambda: self.simple("user-lock")),
            button("Unlock", "object-unlocked", lambda: self.simple("user-unlock")),
            None, button("Delete ...", "list-remove-user", self.delete), stretch_end=False))
        self.refresh()

    def refresh(self):
        status = {}
        for l in ro("users-status").splitlines():
            s = l.split()
            if len(s) >= 2:
                status[s[0]] = {"L": "locked", "NP": "no password", "P": "active"}.get(s[1], s[1])
        groups = {}
        for g in grp.getgrall():
            for m in g.gr_mem:
                groups.setdefault(m, []).append(g.gr_name)
        rows = []
        for u in sorted(pwd.getpwall(), key=lambda x: x.pw_uid):
            if u.pw_uid < 1000 or u.pw_uid >= 60000:
                continue
            gl = groups.get(u.pw_name, [])
            rows.append([u.pw_name, u.pw_gecos.split(",")[0], u.pw_uid, "yes" if "wheel" in gl else "",
                         u.pw_shell, status.get(u.pw_name, ""), ", ".join(sorted(gl))])
        fill(self.t, rows)

    def form(self, title, user=None):
        d = QDialog(self)
        d.setWindowTitle(title)
        f = QFormLayout(d)
        name, full, shell = QLineEdit(), QLineEdit(), QComboBox()
        shell.addItems(login_shells())
        pw1, pw2 = QLineEdit(), QLineEdit()
        for p in (pw1, pw2):
            p.setEchoMode(QLineEdit.EchoMode.Password)
        admin = QCheckBox("Administrator (sudo, group wheel)")
        if user:
            u = pwd.getpwnam(user)
            name.setText(user); name.setEnabled(False)
            full.setText(u.pw_gecos.split(",")[0]); shell.setCurrentText(u.pw_shell)
        f.addRow("User name", name)
        f.addRow("Full name", full)
        f.addRow("Shell", shell)
        if not user:
            f.addRow("Password", pw1)
            f.addRow("Repeat", pw2)
            f.addRow("", admin)
        bb = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        bb.accepted.connect(d.accept); bb.rejected.connect(d.reject)
        f.addRow(bb)
        if d.exec() != QDialog.DialogCode.Accepted:
            return None
        if not user and pw1.text() != pw2.text():
            QMessageBox.warning(self, title, "The passwords are not the same.")
            return None
        return name.text().strip(), full.text().strip(), shell.currentText(), pw1.text(), admin.isChecked()

    def add(self):
        r = self.form("Add user")
        if r and r[0]:
            self.act("Add user %s" % r[0], "user-add", r[0], r[1], r[2], "1" if r[4] else "0", stdin=r[3], quick=False)

    def edit(self):
        u = selected(self.t)
        if u:
            r = self.form("Change user %s" % u, u)
            if r:
                self.act("Change %s" % u, "user-mod", u, r[1], r[2])

    def passwd(self):
        u = selected(self.t)
        if not u:
            return
        p, ok = QInputDialog.getText(self, "Password", "New password for %s:" % u, QLineEdit.EchoMode.Password)
        if ok and p:
            p2, ok = QInputDialog.getText(self, "Password", "Repeat:", QLineEdit.EchoMode.Password)
            if ok and p == p2:
                self.act("Password of %s" % u, "user-passwd", u, stdin=p)
            elif ok:
                QMessageBox.warning(self, "Password", "The passwords are not the same.")

    def groups(self):
        u = selected(self.t)
        if not u:
            return
        d = QDialog(self)
        d.setWindowTitle("Groups of %s" % u)
        v = QVBoxLayout(d)
        lst = QListWidget()
        mine = {g.gr_name for g in grp.getgrall() if u in g.gr_mem}
        for g in sorted(grp.getgrall(), key=lambda g: g.gr_name):
            if g.gr_name == u:
                continue
            it = QListWidgetItem(g.gr_name)
            it.setFlags(it.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            it.setCheckState(Qt.CheckState.Checked if g.gr_name in mine else Qt.CheckState.Unchecked)
            lst.addItem(it)
        v.addWidget(lst)
        bb = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        bb.accepted.connect(d.accept); bb.rejected.connect(d.reject)
        v.addWidget(bb)
        d.resize(360, 520)
        if d.exec() == QDialog.DialogCode.Accepted:
            sel = [lst.item(i).text() for i in range(lst.count()) if lst.item(i).checkState() == Qt.CheckState.Checked]
            self.act("Groups of %s" % u, "user-groups", u, ",".join(sel))

    def simple(self, cmd):
        u = selected(self.t)
        if u:
            self.act("%s %s" % (cmd, u), cmd, u)

    def delete(self):
        u = selected(self.t)
        if not u:
            return
        box = QMessageBox(QMessageBox.Icon.Warning, "Delete user", "Delete the user %s?" % u, parent=self)
        keep = box.addButton("Delete, keep the home folder", QMessageBox.ButtonRole.AcceptRole)
        wipe = box.addButton("Delete with the home folder", QMessageBox.ButtonRole.DestructiveRole)
        box.addButton(QMessageBox.StandardButton.Cancel)
        box.exec()
        if box.clickedButton() in (keep, wipe):
            self.act("Delete %s" % u, "user-del", u, "1" if box.clickedButton() == wipe else "0", quick=False)


class DesktopConfigModule(Module):
    title, desc = "Desktop configuration", "Save, restore and share your Plasma desktop with konsave - and make it the desktop of new users"
    icons = (cci("desktopcfg"), "preferences-desktop", "document-save")

    def build(self):
        self.state = QLabel()
        self.state.setWordWrap(True)
        self.v.addWidget(self.state)
        self.t = table(["Saved desktop (konsave profile)", "Saved"], 0)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(button("Save the current desktop ...", "document-save", self.save),
                              button("Apply", "dialog-ok-apply", self.apply),
                              button("Delete", "edit-delete", self.delete)))
        self.v.addLayout(hbox(button("Export as archive (.knsv) ...", "document-export", self.export),
                              button("Import an archive ...", "document-import", self.import_)))
        g = QGroupBox("Desktop of new users (/etc/skel)")
        gv = QVBoxLayout(g)
        gv.addLayout(hbox(button("Current desktop for new users", "list-add-user", self.skel_current),
                          button("Selected saved desktop", "list-add-user", self.skel_profile),
                          button("From an archive ...", "document-import", self.skel_archive)))
        gv.addLayout(hbox(button("Back to the %s default" % NAME, "edit-undo",
                                 lambda: self.act("Desktop of new users", "skel-desktop", "reset", quick=False))))
        gv.addWidget(note(
            "Accounts created from now on start with this desktop: panels, widgets, colours, themes, shortcuts, "
            "window rules, Konsole and Dolphin settings, wallpapers - what konsave saves from the home folder. "
            "Existing accounts don't change. It stays after updates of the %s packages; the %s default is kept "
            "and comes back with the button above." % (NAME, NAME)))
        self.v.addWidget(g)
        self.v.addWidget(note(
            "<b>konsave</b> saves the Plasma configuration of %s as a profile (in <tt>~/.config/konsave</tt>); "
            "an exported <tt>.knsv</tt> archive also carries wallpapers, colour schemes, icons and fonts from the "
            "home folder and restores the desktop on another PC. After <b>Apply</b>, log out and in again." % USER))
        self.refresh()

    def pdir(self):
        return os.path.join(UHOME, ".config", "konsave", "profiles")

    def profiles(self):
        try:
            return sorted(n for n in os.listdir(self.pdir()) if os.path.isdir(os.path.join(self.pdir(), n)))
        except OSError:
            return []

    def refresh(self):
        import time
        rows = [[n, time.strftime("%Y-%m-%d %H:%M", time.localtime(os.path.getmtime(os.path.join(self.pdir(), n))))]
                for n in self.profiles()]
        fill(self.t, rows)
        sk = os.path.isdir("/etc/%s/skel-custom" % ID)
        self.state.setText("konsave: <b>%s</b> &nbsp; saved desktops of %s: <b>%d</b> &nbsp; new users get: <b>%s</b>" % (
            "installed" if have("konsave") else "not installed (Save installs it)", USER, len(rows),
            "a saved desktop" if sk else "the %s default" % NAME))

    def konsave(self, *args, timeout=180):
        if not have("konsave"):
            if QMessageBox.question(self, "konsave", "konsave is not installed. Install it now?") != QMessageBox.StandardButton.Yes:
                return None
            self.act("Install konsave", "pkg-install", "konsave", quick=False)
            if not have("konsave"):
                return None
        rc, o = sh_user(["konsave"] + list(args), timeout=timeout)
        if rc != 0:
            QMessageBox.warning(self, "konsave", o.strip()[-1500:] or "konsave failed")
            return None
        return o

    def ask_name(self, title, default):
        n, ok = QInputDialog.getText(self, title, "Name (letters, digits, - and _):", text=default)
        n = re.sub(r"[^A-Za-z0-9_-]", "", n or "")
        return n if ok and n else None

    def save(self):
        import time
        n = self.ask_name("Save the current desktop", "desktop-" + time.strftime("%Y%m%d-%H%M"))
        if n and self.konsave("-s", n, "-f") is not None:
            self.refresh()

    def apply(self):
        n = selected(self.t)
        if not n:
            return
        if QMessageBox.question(self, "Apply", "Replace the current desktop settings with \"%s\"?\n"
                                "(Save the current desktop first if you want to keep it.)" % n) != QMessageBox.StandardButton.Yes:
            return
        if self.konsave("-a", n) is not None:
            QMessageBox.information(self, "Apply", "Done - log out and in again to see the whole desktop.")

    def delete(self):
        n = selected(self.t)
        if n and QMessageBox.question(self, "Delete", "Delete the saved desktop \"%s\"?" % n) == QMessageBox.StandardButton.Yes:
            self.konsave("-r", n)
            self.refresh()

    def export(self):
        n = selected(self.t)
        if not n:
            QMessageBox.information(self, "Export", "Select a saved desktop first (or save the current one).")
            return
        d = QFileDialog.getExistingDirectory(self, "Folder for the archive", UHOME)
        if d and self.konsave("-e", n, "-d", d, "-n", n, "-f", timeout=600) is not None:
            QMessageBox.information(self, "Export", "Saved as %s" % os.path.join(d, n + ".knsv"))

    def import_(self):
        f, _ = QFileDialog.getOpenFileName(self, "konsave archive", UHOME, "konsave archives (*.knsv)")
        if f and self.konsave("-i", f, "-f", timeout=600) is not None:
            self.refresh()

    def to_skel(self, knsv_maker):
        """knsv_maker(tmpdir) -> path of a .knsv archive there (made as the user)"""
        rc, tmp = sh_user(["mktemp", "-d", "/tmp/%s-skel.XXXXXX" % ID])
        tmp = tmp.strip()
        if rc != 0 or not tmp.startswith("/tmp/"):
            QMessageBox.warning(self, "Desktop of new users", "no temporary folder: %s" % tmp)
            return
        try:
            a = knsv_maker(tmp)
            if a:
                self.act("Desktop of new users", "skel-desktop", "set", USER, a, quick=False)
        finally:
            sh_user(["rm", "-rf", tmp])
        self.refresh()

    def skel_profile(self, name=None):
        n = name or selected(self.t)
        if not n:
            QMessageBox.information(self, "Desktop of new users", "Select a saved desktop first.")
            return
        def make(tmp):
            if self.konsave("-e", n, "-d", tmp, "-n", "desktop", "-f", timeout=600) is None:
                return None
            return os.path.join(tmp, "desktop.knsv")
        self.to_skel(make)

    def skel_current(self):
        if QMessageBox.question(self, "Desktop of new users", "Give new user accounts the desktop you are using now?") \
                != QMessageBox.StandardButton.Yes:
            return
        if self.konsave("-s", "for-new-users", "-f") is None:
            return
        self.skel_profile("for-new-users")

    def skel_archive(self):
        f, _ = QFileDialog.getOpenFileName(self, "konsave archive for new users", UHOME, "konsave archives (*.knsv)")
        if not f:
            return
        def make(tmp):
            dst = os.path.join(tmp, "desktop.knsv")
            rc, o = sh_user(["cp", "--", f, dst])
            if rc != 0:
                QMessageBox.warning(self, "Desktop of new users", o)
                return None
            return dst
        self.to_skel(make)


class GroupsModule(Module):
    title, desc = "Groups", "Create and delete groups, choose their members"
    icons = (cci("groups"), "system-users", "user-group-properties")

    def build(self):
        self.sys = QCheckBox("Show system groups")
        self.sys.toggled.connect(self.refresh)
        self.v.addWidget(self.sys)
        self.t = table(["Group", "GID", "Members"], 2)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(button("Add ...", "list-add", self.add), button("Members ...", "system-users", self.members),
                              None, button("Delete", "list-remove", self.delete), stretch_end=False))
        self.refresh()

    def refresh(self):
        rows = []
        for g in sorted(grp.getgrall(), key=lambda g: g.gr_gid):
            if g.gr_gid < 1000 and not self.sys.isChecked():
                if g.gr_name not in ("wheel", "audio", "video", "input", "render", "lp", "storage", "network",
                                     "docker", "libvirt", "kvm", "vboxusers", "gamemode", "users", "sudo"):
                    continue
            rows.append([g.gr_name, g.gr_gid, ", ".join(g.gr_mem)])
        fill(self.t, rows)

    def add(self):
        n, ok = QInputDialog.getText(self, "Add group", "Group name:")
        if ok and n.strip():
            self.act("Add group %s" % n, "group-add", n.strip())

    def members(self):
        g = selected(self.t)
        if not g:
            return
        cur = set(grp.getgrnam(g).gr_mem)
        d = QDialog(self); d.setWindowTitle("Members of %s" % g)
        v = QVBoxLayout(d)
        lst = QListWidget()
        for u in sorted(pwd.getpwall(), key=lambda x: x.pw_name):
            if 1000 <= u.pw_uid < 60000 or u.pw_name in cur:
                it = QListWidgetItem(u.pw_name)
                it.setFlags(it.flags() | Qt.ItemFlag.ItemIsUserCheckable)
                it.setCheckState(Qt.CheckState.Checked if u.pw_name in cur else Qt.CheckState.Unchecked)
                lst.addItem(it)
        v.addWidget(lst)
        bb = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        bb.accepted.connect(d.accept); bb.rejected.connect(d.reject)
        v.addWidget(bb)
        if d.exec() == QDialog.DialogCode.Accepted:
            sel = [lst.item(i).text() for i in range(lst.count()) if lst.item(i).checkState() == Qt.CheckState.Checked]
            self.act("Members of %s" % g, "group-members", g, ",".join(sel))

    def delete(self):
        g = selected(self.t)
        if g and QMessageBox.question(self, "Delete group", "Delete the group %s?" % g) == QMessageBox.StandardButton.Yes:
            self.act("Delete group %s" % g, "group-del", g)


# ============================================================ System: drivers
def gpus():
    res = []
    block = []
    for l in out(["lspci", "-nnk"]).splitlines() + [""]:
        if l and not l[0].isspace():
            if block:
                res.append(block)
            block = [l]
        elif l:
            block.append(l)
    if block:
        res.append(block)
    g = []
    for b in res:
        if re.search(r"VGA|3D controller|Display controller", b[0]):
            drv = next((x.split(":", 1)[1].strip() for x in b if "Kernel driver in use" in x), "none")
            g.append((b[0].split(": ", 1)[-1], drv))
    return g


def nvidia_generation(name):
    if "NVIDIA" not in name.upper():
        return None
    if re.search(r" G[MPVKF][0-9]|GeForce GTX [679]|GTX 10[0-9]{2}|Quadro [KMP][0-9]|TITAN X", name):
        return "legacy"
    return "new"


class DriversModule(Module):
    title, desc = "Drivers", "Graphics drivers (NVIDIA, AMD, Intel), firmware"
    icons = (cci("drivers"), "video-display", "preferences-desktop-display")

    def build(self):
        self.t = table(["Graphics card", "Driver in use"], 0)
        self.t.setMaximumHeight(150)
        self.v.addWidget(self.t)
        self.rec = QLabel(); self.rec.setWordWrap(True)
        self.v.addWidget(self.rec)
        g = QGroupBox("NVIDIA")
        gv = QVBoxLayout(g)
        self.nvstate = QLabel(); self.nvstate.setWordWrap(True); gv.addWidget(self.nvstate)
        self.kt = table(["Kernel", "Version", "NVIDIA module", "Headers"], 0)
        self.kt.setMaximumHeight(120)
        gv.addWidget(self.kt)
        gv.addLayout(hbox(
            button("Install: new cards (GTX 16xx, RTX - open modules)", "download", lambda: self.nv("install-new")),
            button("Install: older cards (GTX 750 - 10xx, 580 driver)", "download", lambda: self.nv("install-legacy")),
            button("Build the module for every kernel", "run-build", lambda: self.nv("rebuild")),
            button("Remove NVIDIA driver (nouveau)", "edit-delete", lambda: self.nv("remove"))))
        gv.addWidget(note("New cards (GTX 16xx, RTX 20xx and newer): the ready-made open kernel modules of every "
                          "CachyOS kernel (<tt>linux-cachyos-nvidia-open</tt>, driver at the same version); kernels without "
                          "such a package get the module built with DKMS. Older cards: the 580 driver (DKMS). Early KMS, "
                          "<tt>nvidia-drm.modeset=1 nvidia-drm.fbdev=1</tt> and the suspend / resume services are "
                          "set up, the boot menu is updated. Laptops with Intel/AMD + NVIDIA: start a program on the NVIDIA "
                          "GPU with <tt>prime-run program</tt>. Reboot afterwards."))
        self.v.addWidget(g)
        g = QGroupBox("AMD / Intel and more")
        gv = QVBoxLayout(g)
        gv.addLayout(hbox(
            button("Vulkan + video acceleration (AMD)", "download", lambda: self.pkgs(
                "vulkan-radeon", "lib32-vulkan-radeon", "libva-mesa-driver", "mesa-vdpau")),
            button("Vulkan + video acceleration (Intel)", "download", lambda: self.pkgs(
                "vulkan-intel", "lib32-vulkan-intel", "intel-media-driver")),
            button("Broadcom Wi-Fi (wl)", "network-wireless", lambda: self.pkgs("broadcom-wl-dkms")),
            button("Firmware updates (fwupd)", "system-software-update", self.fw)))
        self.v.addWidget(g)
        self.v.addStretch(1)
        self.refresh()

    def refresh(self):
        gs = gpus()
        fill(self.t, [list(x) for x in gs])
        gen = next((nvidia_generation(n) for n, _ in gs if nvidia_generation(n)), None)
        self.rec.setText("Recommended NVIDIA driver for this PC: <b>%s</b>" % (
            {"new": "new cards (open kernel modules)", "legacy": "older cards (580 driver)"}[gen]) if gen else
            "No NVIDIA card found - AMD and Intel use the open Mesa drivers that are always installed.")
        nv = [p for p in out(["pacman", "-Qq"]).splitlines() if re.match(r"^(lib32-)?nvidia", p)]
        st = ro("nvidia-status")
        rows, loaded = [], ""
        for l in st.splitlines():
            m = re.match(r"^kernel (\S+) (\S+) module=(\S+) headers=(\S+)", l)
            if m:
                rows.append([m.group(1), m.group(2), "built" if m.group(3) == "yes" else "MISSING", "yes" if m.group(4) == "yes" else "no"])
            elif l.startswith("loaded "):
                loaded = l[7:].strip()
        fill(self.kt, rows)
        missing = [r[0] for r in rows if r[2] == "MISSING"]
        self.nvstate.setText("Installed: <b>%s</b><br>Loaded now: <b>%s</b>%s" % (
            ", ".join(nv) if nv else "no NVIDIA driver", loaded or "no NVIDIA module",
            ("<br><span style='color:#d9534f'>No NVIDIA module for %s - press <b>Build the module for every kernel</b>, "
             "then reboot.</span>" % ", ".join(missing)) if nv and missing else ""))

    def nv(self, what):
        if what == "remove" and QMessageBox.question(self, "NVIDIA", "Remove the NVIDIA driver?") != QMessageBox.StandardButton.Yes:
            return
        self.act("NVIDIA driver", "nvidia", what, quick=False)

    def pkgs(self, *p):
        self.act("Install %s" % " ".join(p), "pkg-install", *p, quick=False)

    def fw(self):
        if not have("fwupdmgr"):
            self.pkgs("fwupd")
        open_terminal(["sh", "-c", "fwupdmgr refresh; fwupdmgr get-updates; fwupdmgr update; read -rp 'Enter to close ' _"])


# ============================================================ System: kernels
KERNELS = [("linux-cachyos", "CachyOS: BORE scheduler, -O3, for speed and gaming (default)"),
           ("linux-cachyos-lts", "CachyOS long-term support"),
           ("linux-cachyos-bore", "CachyOS kernel, BORE scheduler only"),
           ("linux-cachyos-rt-bore", "CachyOS real-time kernel + BORE"),
           ("linux", "Arch Linux kernel"), ("linux-lts", "Long-term support kernel"),
           ("linux-zen", "Zen: tuned for desktops and low latency"),
           ("linux-hardened", "Hardened: extra security features")]


class KernelsModule(Module):
    title, desc = "Kernels", "Install and remove kernels (headers for DKMS drivers included)"
    icons = (cci("kernels"), "preferences-system-linux", "computer")

    def build(self):
        self.running = QLabel(); self.v.addWidget(self.running)
        self.t = table(["Kernel", "Installed", "Available", "Description"], 3)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(button("Install", "download", self.install),
                              button("Remove", "edit-delete", self.remove)))
        self.v.addWidget(note("The newest CachyOS kernel is the default boot entry; every other kernel gets its own "
                              "entry. Drivers built with DKMS (NVIDIA, VirtualBox) are built for new kernels automatically."))
        self.refresh()

    def refresh(self):
        r = os.uname().release
        pb = read_file("/usr/lib/modules/%s/pkgbase" % r).strip()
        self.running.setText("Running kernel: <b>%s</b> %s" % (r, "(%s)" % pb if pb else ""))
        avail = {}
        for l in out(["pacman", "-Sl"], timeout=60).splitlines():
            s = l.split()
            if len(s) >= 3 and s[1] in dict(KERNELS) and s[1] not in avail:
                avail[s[1]] = "%s (%s)" % (s[2], s[0])
        rows = []
        for k, d in KERNELS:
            iv = out(["pacman", "-Q", k]).split()
            iv = iv[1] if len(iv) == 2 and iv[0] == k else ""
            if not iv and k not in avail:
                continue
            it = QTableWidgetItem(icon("emblem-success") if iv else QIcon(), k)
            rows.append([it, iv, avail.get(k, "-"), d + (" - running" if k == pb else "")])
        fill(self.t, rows)

    def install(self):
        k = selected(self.t)
        if k:
            self.act("Install %s" % k, "kernel-install", k, quick=False)

    def remove(self):
        k = selected(self.t)
        if k and QMessageBox.question(self, "Remove kernel", "Remove %s and its headers?" % k) == QMessageBox.StandardButton.Yes:
            self.act("Remove %s" % k, "kernel-remove", k, quick=False)


# ============================================================ System: boot loader
class BootModule(Module):
    title, desc = "Boot loader", "GRUB (rEFInd, Limine, systemd-boot detected): default entry, time-out, kernel parameters, theme"
    icons = (cci("boot"), "grub-customizer", "system-reboot")

    def build(self):
        self.bl = QLabel(); self.v.addWidget(self.bl)
        g = QGroupBox("GRUB")
        f = QFormLayout(g)
        self.default = QComboBox()
        self.timeout = QSpinBox(); self.timeout.setRange(-1, 600); self.timeout.setSuffix(" s")
        self.style = QComboBox(); self.style.addItems(["menu", "countdown", "hidden"])
        self.cmdline = QLineEdit()
        self.gfx = QComboBox(); self.gfx.setEditable(True)
        self.gfx.addItems(["auto", "1920x1080", "1600x900", "1366x768", "1280x1024", "1024x768"])
        self.theme = QComboBox()
        self.osp = QCheckBox("Look for other systems (Windows, other Linux) on all disks")
        self.sub = QCheckBox("Put the extra entries of each kernel in a submenu")
        f.addRow("Default entry", self.default)
        f.addRow("Time-out", self.timeout)
        f.addRow("Menu style", self.style)
        f.addRow("Kernel parameters", self.cmdline)
        f.addRow("Resolution", self.gfx)
        f.addRow("Theme", self.theme)
        f.addRow("", self.osp)
        f.addRow("", self.sub)
        f.addRow("", hbox(button("Apply and update the boot menu", "dialog-ok-apply", self.apply),
                          button("Grub Customizer", "grub-customizer", self.customizer)))
        self.v.addWidget(g)
        self.v.addStretch(1)
        self.refresh()

    def g(self, key, default=""):
        m = re.findall(r"^%s=[\"']?(.*?)[\"']?\s*$" % key, read_file("/etc/default/grub"), re.M)
        return m[-1] if m else default

    def refresh(self):
        bl = read_file("/etc/%s/bootloader" % ID).strip()        # written by the installer
        if not bl:
            if os.path.isdir("/boot/loader/entries") or os.path.isdir("/efi/loader/entries"):
                bl = "systemd-boot"
            elif os.path.exists("/boot/grub/grub.cfg"):
                bl = "grub"
            else:
                bl = "limine / refind / other"
        hint = {"grub": "",
                "systemd-boot": " (kernel parameters also go to <tt>/etc/kernel/cmdline</tt>%s; GRUB stays installed as "
                                "the second entry - the GRUB settings below are for it)" % (
                                    " and <tt>/etc/sdboot-manage.conf</tt>" if os.path.exists("/etc/sdboot-manage.conf") else "")}.get(
            bl, " (GRUB stays installed as the second entry - these settings are for GRUB; kernel parameters also go to "
                "<tt>/etc/kernel/cmdline</tt>)")
        self.bl.setText("Boot menu of this system: <b>%s</b>%s" % (bl, hint))
        self.default.clear()
        self.default.addItem("First entry (newest default kernel)", "0")
        self.default.addItem("The entry booted last time", "saved")
        for e in ro("grub-entries").splitlines():
            if e.strip():
                self.default.addItem(e.strip(), "entry:" + e.strip())
        d = self.g("GRUB_DEFAULT", "0")
        self.default.setCurrentIndex(1 if d == "saved" else 0)
        try:
            self.timeout.setValue(int(self.g("GRUB_TIMEOUT", "5")))
        except ValueError:
            self.timeout.setValue(5)
        self.style.setCurrentText(self.g("GRUB_TIMEOUT_STYLE", "menu"))
        self.cmdline.setText(self.g("GRUB_CMDLINE_LINUX_DEFAULT"))
        self.gfx.setCurrentText(self.g("GRUB_GFXMODE", "auto"))
        self.theme.clear()
        self.theme.addItem("(no theme)", "")
        for base in ("/boot/grub/themes", "/usr/share/grub/themes"):
            if os.path.isdir(base):
                for t in sorted(os.listdir(base)):
                    p = "%s/%s/theme.txt" % (base, t)
                    if os.path.exists(p):
                        self.theme.addItem("%s (%s)" % (t, base), p)
        i = self.theme.findData(self.g("GRUB_THEME"))
        self.theme.setCurrentIndex(max(i, 0))
        self.osp.setChecked(self.g("GRUB_DISABLE_OS_PROBER", "true") == "false")
        self.sub.setChecked(self.g("GRUB_DISABLE_SUBMENU", "y") not in ("y", "true"))

    def apply(self):
        data = self.default.currentData()
        sets = [("GRUB_DEFAULT", "saved" if str(data).startswith(("saved", "entry:")) else "0"),
                ("GRUB_TIMEOUT", str(self.timeout.value())),
                ("GRUB_TIMEOUT_STYLE", self.style.currentText()),
                ("GRUB_CMDLINE_LINUX_DEFAULT", self.cmdline.text().strip()),
                ("GRUB_GFXMODE", self.gfx.currentText().strip() or "auto"),
                ("GRUB_THEME", self.theme.currentData() or ""),
                ("GRUB_DISABLE_OS_PROBER", "false" if self.osp.isChecked() else "true"),
                ("GRUB_DISABLE_SUBMENU", "false" if self.sub.isChecked() else "y")]
        self.act("GRUB settings", "grub-set", *[x for kv in sets for x in kv])
        self.act("Update the boot menu", "grub-update", quick=False)
        if str(data).startswith("entry:"):
            self.act("Default entry", "grub-default", data[6:])

    def customizer(self):
        if not launch(["grub-customizer"], root=True):
            if QMessageBox.question(self, "Grub Customizer", "Grub Customizer is not installed. Install it now?") == QMessageBox.StandardButton.Yes:
                self.act("Install Grub Customizer", "pkg-install", "grub-customizer", quick=False)


# ============================================================ System: printing
class PrintingModule(Module):
    title, desc = "Printing & scanning", "Printers (CUPS), drivers, scanners"
    icons = (cci("printing"), "printer", "document-print")

    def build(self):
        self.svcbox = service_box(self, "cups", "Printing service (CUPS)")
        self.v.addWidget(self.svcbox)
        self.printers = QPlainTextEdit(); self.printers.setReadOnly(True); self.printers.setMaximumHeight(160)
        self.v.addWidget(QLabel("<b>Printers</b>"))
        self.v.addWidget(self.printers)
        self.v.addLayout(hbox(
            button("Printer settings", "printer", lambda: launch(["kcmshell6", "kcm_printer_manager"],
                                                                  ["system-config-printer"], ["xdg-open", "http://localhost:631"])),
            button("Install printing support", "download", lambda: self.act(
                "Printing support", "pkg-install", "cups", "cups-filters", "cups-pdf", "gutenprint",
                "hplip", "system-config-printer", "print-manager", quick=False)),
            button("Install scanning support", "scanner", lambda: self.act(
                "Scanning support", "pkg-install", "sane", "sane-airscan", "simple-scan", quick=False)),
            button("Scan a document", "scanner", lambda: launch(["skanpage"], ["simple-scan"], ["skanlite"]))))
        self.v.addStretch(1)
        self.refresh()

    def refresh(self):
        self.svcbox.update_state()
        self.printers.setPlainText(out(["lpstat", "-p", "-d"]) if have("lpstat") else "CUPS is not installed.")


# ============================================================ System: hardware
class HardwareModule(Module):
    title, desc = "Hardware", "Processor, memory, disks, graphics, PCI and USB devices, sensors"
    icons = (cci("hardware"), "hwinfo", "computer")

    def build(self):
        self.tabs = QTabWidget()
        self.v.addWidget(self.tabs)
        self.v.addLayout(hbox(button("Save report ...", "document-save", self.save),
                              button("System information", "hwinfo", lambda: launch(["kinfocenter"], ["hardinfo2"])),
                              button("CPU-X", "cpu", lambda: launch(["cpu-x"]))))
        self.refresh()

    def section(self, title, text):
        e = QPlainTextEdit(text)
        e.setReadOnly(True)
        e.setFont(QFont("monospace"))
        self.tabs.addTab(e, title)

    def refresh(self):
        self.tabs.clear()
        dmi = lambda f: read_file("/sys/class/dmi/id/" + f).strip()
        mem = read_file("/proc/meminfo")
        mt = re.search(r"MemTotal:\s+(\d+)", mem)
        summary = [
            "Computer:   %s %s" % (dmi("sys_vendor"), dmi("product_name")),
            "Board:      %s %s (BIOS %s %s)" % (dmi("board_vendor"), dmi("board_name"), dmi("bios_version"), dmi("bios_date")),
            "Processor:  %s" % (re.search(r"model name\s*:\s*(.*)", read_file("/proc/cpuinfo")) or [None, "?"])[1],
            "Cores:      %s" % os.cpu_count(),
            "Memory:     %.1f GiB" % (int(mt.group(1)) / 1048576 if mt else 0),
            "Kernel:     %s" % os.uname().release,
            "Graphics:   %s" % "; ".join("%s [%s]" % g for g in gpus()),
            "Firmware:   %s" % ("UEFI" if os.path.isdir("/sys/firmware/efi") else "BIOS (legacy)"),
        ]
        self.section("Summary", "\n".join(summary))
        self.section("Processor", out(["lscpu"]))
        self.section("Memory", out(["free", "-h"]) + "\n\n" + mem)
        self.section("Disks", out(["lsblk", "-o", "NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS,MODEL"]) + "\n\n" + out(["df", "-h", "-x", "tmpfs", "-x", "devtmpfs"]))
        self.section("PCI", out(["lspci", "-nnk"]))
        self.section("USB", out(["lsusb"]) if have("lsusb") else "usbutils is not installed")
        self.section("Sensors", out(["sensors"]) if have("sensors") else "lm_sensors is not installed (sudo pacman -S lm_sensors)")

    def save(self):
        path = os.path.join(UHOME, "%s-hardware-report.txt" % ID)
        with open(path, "w") as f:
            for i in range(self.tabs.count()):
                f.write("===== %s =====\n%s\n\n" % (self.tabs.tabText(i), self.tabs.widget(i).toPlainText()))
        if ROOT:
            os.chown(path, UPW.pw_uid, UPW.pw_gid)
        QMessageBox.information(self, "Hardware report", "Saved as %s" % path)


# ============================================================ System: default shell
SHELLS = [("bash", "bash", "/usr/bin/bash", "GNU Bash - the standard shell, scripts written for Linux use it"),
          ("fish", "fish", "/usr/bin/fish", "Friendly: suggestions and colours as you type, no setup needed"),
          ("zsh", "zsh", "/usr/bin/zsh", "Z shell: like bash with more features, very configurable"),
          ("nushell", "nushell", "/usr/bin/nu", "Nushell: commands work with tables and structured data"),
          ("elvish", "elvish", "/usr/bin/elvish", "Elvish: modern scripting language and interactive shell"),
          ("xonsh", "xonsh", "/usr/bin/xonsh", "Xonsh: a shell where you can also write Python"),
          ("tcsh", "tcsh", "/usr/bin/tcsh", "C shell (BSD style)"),
          ("mksh", "mksh", "/usr/bin/mksh", "MirBSD Korn shell, small and POSIX")]


class ShellModule(Module):
    title, desc = "Default shell", "Login shell for you and for root: bash, fish, zsh, nushell ..."
    icons = (cci("shell"), "utilities-terminal", "konsole")

    def build(self):
        self.state = QLabel()
        self.v.addWidget(self.state)
        self.t = table(["Shell", "Program", "Installed", "Used by", "Description"], 4)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(
            button("Use for me (%s)" % USER, cci("users"), lambda: self.use([USER])),
            button("Use for root", "dialog-password", lambda: self.use(["root"])),
            button("Use for both", "system-users", lambda: self.use([USER, "root"]) if USER != "root" else self.use(["root"]))))
        self.v.addWidget(note("Shells that are not installed yet are installed first. New terminal windows use the new "
                              "shell; the desktop session picks it up at the next login. With fish, %s also sets up "
                              "fastfetch in every new terminal." % NAME))
        self.v.addStretch(1)
        self.refresh()

    def current(self, user):
        try:
            return pwd.getpwnam(user).pw_shell
        except KeyError:
            return "?"

    def refresh(self):
        me, rt = self.current(USER), self.current("root")
        self.state.setText("Your shell (%s): <b>%s</b> &nbsp;&nbsp; root: <b>%s</b>" % (USER, me, rt))
        rows = []
        real = lambda p: os.path.realpath(p) if os.path.exists(p) else p
        for name, pkg, path, dsc in SHELLS:
            users = [u for u, s in ((USER, me), ("root", rt)) if real(s) == real(path) or s in (path, "/bin/" + os.path.basename(path))]
            rows.append([QTableWidgetItem(icon(cci("shell")), name), path, "yes" if os.path.exists(path) else "",
                         ", ".join(dict.fromkeys(users)), dsc])
        fill(self.t, rows)

    def use(self, users):
        n = selected(self.t)
        sh_def = next((x for x in SHELLS if x[0] == n), None)
        if not sh_def:
            QMessageBox.information(self, "Default shell", "Choose a shell in the list first.")
            return
        name, pkg, path, _ = sh_def
        if not os.path.exists(path):
            extra = ["%s-shell-%s" % (ID, name)] if sh(["pacman", "-Si", "%s-shell-%s" % (ID, name)])[0] == 0 else []
            self.act("Install %s" % name, "pkg-install", pkg, *extra, quick=False)
            if not os.path.exists(path):
                return
        for u in users:
            self.act("Shell of %s: %s" % (u, name), "shell-set", u, path)


# ============================================================ Install & update: updates
def collect_updates():
    rows, notes = [], []
    rc, o = sh(["checkupdates"], timeout=180) if have("checkupdates") else (1, "")
    for l in o.splitlines():
        m = re.match(r"^(\S+) (\S+) -> (\S+)", l)
        if m:
            rows.append([m.group(1), m.group(2), m.group(3), "repositories"])
    if rc not in (0, 2) and have("checkupdates"):
        notes.append("repositories: " + (o.strip().splitlines() or ["no answer"])[-1])
    helper = "paru" if have("paru") else "yay" if have("yay") else None
    if helper:
        _, o = sh_user([helper, "-Qua"], timeout=180)
        for l in o.splitlines():
            m = re.match(r"^(\S+) (\S+) -> (\S+)", l)
            if m:
                rows.append([m.group(1), m.group(2), m.group(3), "AUR (%s)" % helper])
    if have("flatpak"):
        for scope, runner in (("--system", sh), ("--user", sh_user)):
            _, o = runner(["flatpak", "remote-ls", scope, "--updates", "--app", "--columns=application,version"], timeout=120)
            for l in o.splitlines():
                p = l.split("\t")
                if p and "." in p[0]:
                    rows.append([p[0], "", p[1] if len(p) > 1 else "", "Flatpak (%s)" % scope[2:]])
    return rows, notes


class UpdatesModule(Module):
    title, desc = "Updates", "Cachy-Update: CachyOS, Arch, Chaotic-AUR, AUR and Flatpak updates"
    icons = (cci("updates"), "system-software-update")

    def build(self):
        self.state = QLabel()
        self.v.addWidget(self.state)
        self.t = table(["Package / app", "Installed", "New version", "Source"], 0)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(
            button("Check again", "view-refresh", self.check),
            button("Update everything ...", cci("updates"), self.update_all,
                   "Cachy-Update in a terminal: repositories, AUR and Flatpak, Arch news, orphans, pacdiff"),
            button("Repository packages only", "run-build-install",
                   lambda: self.act("Update the repository packages", "sys-update", quick=False)),
            button("Flatpak apps only", cci("flatpak"), lambda: self.act("Update Flatpak apps", "flatpak-update", quick=False))))
        self.tray = QCheckBox("Show Cachy-Update in the system tray (it checks for updates at boot and once a day)")
        self.tray.setChecked(not os.path.exists(self.flag()))
        self.tray.toggled.connect(self.set_tray)
        self.v.addWidget(self.tray)
        self.v.addWidget(note("<b>Update everything</b> runs <tt>cachy-update</tt> in a terminal: repository packages, "
                              "AUR packages (paru / yay) and Flatpak apps, then the Arch Linux news, orphan packages, "
                              "the package cache, <tt>.pacnew</tt> files and services that need a restart. AUR packages "
                              "are always built as your user, never as root. Settings: <tt>~/.config/cachy-update/cachy-update.conf</tt>."))
        self.check()

    def flag(self):
        """a hidden copy of the autostart entry in the user's autostart folder switches the tray off"""
        return os.path.join(UHOME, ".config", "autostart", "%s-cachy-update-tray.desktop" % ID)

    def set_tray(self, on):
        if on:
            sh_user(["rm", "-f", self.flag()])
            if have("cachy-update"):
                as_user(["cachy-update", "--tray"])
        else:
            sh_user(["sh", "-c", 'mkdir -p "${1%/*}" && printf "[Desktop Entry]\\nType=Application\\nName=Cachy-Update\\nHidden=true\\n" > "$1"; '
                     'pkill -u "$(id -u)" -f "/usr/lib/cachy-update/[c]achy-update-tray|cachy-update --[t]ray" || true', "sh", self.flag()])

    def refresh(self):
        self.check()

    def check(self):
        self.state.setText("Checking for updates ... (repositories, AUR, Flatpak)")
        background(self, collect_updates, self.show_updates)

    def show_updates(self, res):
        if isinstance(res, Exception):
            self.state.setText("Could not check for updates: %s" % res)
            return
        rows, notes = res
        fill(self.t, rows)
        n = {}
        for r in rows:
            k = r[3].split(" ")[0]
            n[k] = n.get(k, 0) + 1
        txt = ("<b>%d updates</b>: %s" % (len(rows), ", ".join("%s %d" % kv for kv in n.items()))) if rows \
            else "<b>The system is up to date.</b>"
        self.state.setText(txt + ("<br><i>%s</i>" % "; ".join(notes) if notes else ""))

    def update_all(self):
        if have("cachy-update"):
            open_terminal(["sh", "-c", "cachy-update; read -rp 'Enter to close ' _"])
        elif have("topgrade"):
            open_terminal(["sh", "-c", "topgrade; read -rp 'Enter to close ' _"])
        else:
            open_terminal(["sh", "-c", "paru -Syu || yay -Syu || sudo pacman -Syu; read -rp 'Enter to close ' _"])


# ============================================================ Install & update: software
def parse_search(text, installed_only=False):
    rows, cur = [], None
    for l in text.splitlines():
        m = re.match(r"^(\S+)/(\S+) (\S+)(.*)$", l)
        if m:
            inst = "yes" if (installed_only or "[installed" in m.group(4).lower() or "[Installed" in m.group(4)) else ""
            cur = [m.group(2), m.group(3), m.group(1), inst, ""]
            rows.append(cur)
        elif cur is not None and l.startswith(" "):
            cur[4] = (cur[4] + " " + l.strip()).strip()
    return rows


class SoftwareModule(Module):
    title, desc = "Software", "Add or remove packages from the repositories and the AUR - or open the CachyOS Package Installer"
    icons = (cci("software"), "system-software-install", "package-x-generic")

    def build(self):
        self.v.addLayout(hbox(
            button("Package Installer (repositories, AUR, Flatpak, AppImages)", "system-software-install",
                   lambda: launch(["cachyos-pi"], ["cachyos-packageinstaller"]) or self.missing("cachyos-packageinstaller")),
            button("Bazaar (Flathub apps)", "io.github.kolunmi.Bazaar",
                   lambda: self.flatpak_app("io.github.kolunmi.Bazaar", "Bazaar")),
            button("Gear Lever (AppImages)", "it.mijorus.gearlever",
                   lambda: self.flatpak_app("it.mijorus.gearlever", "Gear Lever"))))
        self.q = QLineEdit()
        self.q.setPlaceholderText("Search packages, e.g. gimp, obs-studio, steam ...")
        self.q.returnPressed.connect(self.search)
        self.src = QComboBox()
        self.src.addItems(["Repositories", "AUR", "Installed packages"])
        self.v.addLayout(hbox(self.q, self.src, button("Search", "edit-find", self.search), stretch_end=False))
        self.state = QLabel()
        self.v.addWidget(self.state)
        self.t = table(["Package", "Version", "Repository", "Installed", "Description"], 4)
        self.t.doubleClicked.connect(self.info)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(button("Install", "download", self.install), button("Remove", "edit-delete", self.remove),
                              button("Details", "documentation", self.info)))
        self.v.addWidget(note("Repository packages are installed by pacman; AUR packages are built with paru (or yay) as %s in "
                              "a terminal (you can read their PKGBUILD there first)." % USER))

    def flatpak_app(self, app, name):
        """start a Flathub app - installed first (with its runtime) when it isn't there yet"""
        if sh(["flatpak", "info", "--system", app])[0] != 0:
            if QMessageBox.question(self, name, "%s is not installed. Install it from Flathub now?\n"
                                    "(the first Flatpak app also downloads its runtime, several hundred MB)" % name) \
                    != QMessageBox.StandardButton.Yes:
                return
            self.act("Install %s" % name, "flatpak-install", app, quick=False)
            if sh(["flatpak", "info", "--system", app])[0] != 0:
                return
        as_user(["flatpak", "run", app])

    def missing(self, pkg):
        if QMessageBox.question(self, pkg, "%s is not installed. Install it now?" % pkg) == QMessageBox.StandardButton.Yes:
            self.act("Install %s" % pkg, "pkg-install", pkg, quick=False)

    def search(self):
        q = self.q.text().strip()
        mode = self.src.currentIndex()
        if not q and mode != 2:
            return
        if not re.match(r"^[A-Za-z0-9 ._+@-]*$", q):
            self.state.setText("Use letters, numbers and . _ + - only.")
            return
        self.state.setText("Searching ...")
        words = q.split()

        def work():
            if mode == 0:
                return parse_search(sh(["pacman", "-Ss"] + words, timeout=60)[1])
            if mode == 1:
                aur = "paru" if have("paru") else "yay"
                return parse_search(sh_user([aur, "-Ssa"] + words, timeout=90)[1])
            return parse_search(sh(["pacman", "-Qs"] + words, timeout=60)[1], installed_only=True)
        background(self, work, self.show_results)

    def show_results(self, rows):
        if isinstance(rows, Exception):
            rows = []
        fill(self.t, rows[:500])
        self.state.setText("%d packages found%s" % (len(rows), " (first 500 shown)" if len(rows) > 500 else ""))

    def sel(self):
        r = self.t.currentRow()
        if r < 0:
            return None, None
        return self.t.item(r, 0).text(), self.t.item(r, 2).text()

    def install(self):
        name, repo = self.sel()
        if not name or not re.match(r"^[a-z0-9@._+-]+$", name):
            return
        if repo == "aur":
            aur = "paru" if have("paru") else "yay"
            open_terminal(["sh", "-c", '%s -S "$1"; echo; read -rp "Press Enter to close " _' % aur, "sh", name])
        else:
            self.act("Install %s" % name, "pkg-install", name, quick=False)
            self.search()

    def remove(self):
        name, _ = self.sel()
        if name and QMessageBox.question(self, "Remove", "Remove %s (and the dependencies only it needs)?" % name) \
                == QMessageBox.StandardButton.Yes:
            self.act("Remove %s" % name, "pkg-remove", name, quick=False)
            self.search()

    def info(self, *_):
        name, repo = self.sel()
        if not name:
            return
        txt = out(["pacman", "-Qi", name]) if installed(name) else ""
        if not txt:
            txt = sh_user(["paru" if have("paru") else "yay", "-Si", name], 60)[1] if repo == "aur" else out(["pacman", "-Si", name])
        d = QDialog(self)
        d.setWindowTitle(name)
        d.resize(720, 520)
        v = QVBoxLayout(d)
        e = QPlainTextEdit(txt)
        e.setReadOnly(True)
        e.setFont(QFont("monospace"))
        v.addWidget(e)
        d.exec()


# ============================================================ Install & update: mirrors
MIRRORLISTS = [("cachyos", "CachyOS", "/etc/pacman.d/cachyos-mirrorlist"),
               ("cachyos-v3", "CachyOS x86-64-v3", "/etc/pacman.d/cachyos-v3-mirrorlist"),
               ("cachyos-v4", "CachyOS x86-64-v4", "/etc/pacman.d/cachyos-v4-mirrorlist"),
               ("chaotic", "Chaotic-AUR", "/etc/pacman.d/chaotic-mirrorlist"),
               ("arch", "Arch Linux (core, extra, multilib)", "/etc/pacman.d/mirrorlist")]


class MirrorsModule(Module):
    title, desc = "Fastest mirrors", "Find and save the fastest download servers of every repository"
    icons = (cci("mirrors"), "network-server", "speedometer")

    def build(self):
        self.t = table(["Mirror list", "File", "Servers", "First server"], 3)
        self.t.itemSelectionChanged.connect(self.show_file)
        self.v.addWidget(self.t)
        self.count = QSpinBox()
        self.count.setRange(1, 50)
        self.count.setValue(10)
        self.v.addLayout(hbox(QLabel("Keep the"), self.count, QLabel("fastest mirrors"),
                              button("Find and save the fastest mirrors", cci("mirrors"), self.rank),
                              button("Restore the previous list", "edit-undo", self.restore)))
        self.ctry = QLineEdit()
        self.ctry.setPlaceholderText("countries, e.g. DE,NL,FR (empty: all)")
        self.ctry.setMaximumWidth(260)
        self.v.addLayout(hbox(button("Rank CachyOS + Arch with cachyos-rate-mirrors", "speedometer",
                                     lambda: self.act("cachyos-rate-mirrors", "cachyos-rate-mirrors", *self.countries(), quick=False)),
                              QLabel("only from:"), self.ctry))
        self.view = QPlainTextEdit()
        self.view.setReadOnly(True)
        self.view.setFont(QFont("monospace"))
        self.view.setMaximumHeight(170)
        self.v.addWidget(self.view)
        self.v.addWidget(note("<b>cachyos-rate-mirrors</b> (CachyOS's own tool) ranks the CachyOS and Arch lists in one go "
                              "(with countries: only mirrors in them, <tt>--include-countries</tt>). "
                              "Or tick the lists to test here: Arch and CachyOS are rated with <i>rate-mirrors</i> (all official "
                              "mirrors); the others with a download speed test of every known mirror. The previous "
                              "list is kept (<tt>.cc-bak</tt>), all known mirrors in <tt>.all</tt>; the package "
                              "databases are refreshed afterwards."))
        self.refresh()

    def refresh(self):
        rows = []
        for key, label, f in MIRRORLISTS:
            if not os.path.exists(f):
                continue
            srv = re.findall(r"^\s*Server\s*=\s*(\S+)", read_file(f), re.M)
            it = QTableWidgetItem(label)
            it.setData(Qt.ItemDataRole.UserRole, key)
            it.setFlags(it.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            it.setCheckState(Qt.CheckState.Checked)
            rows.append([it, f, len(srv), srv[0] if srv else "-"])
        fill(self.t, rows)
        self.show_file()

    def chosen(self):
        return [self.t.item(r, 0).data(Qt.ItemDataRole.UserRole) for r in range(self.t.rowCount())
                if self.t.item(r, 0).checkState() == Qt.CheckState.Checked]

    def show_file(self):
        r = self.t.currentRow()
        f = self.t.item(r, 1).text() if r >= 0 else "/etc/pacman.d/cachyos-mirrorlist"
        self.view.setPlainText("\n".join(l for l in read_file(f).splitlines() if l.strip() and not l.startswith("##")))

    def countries(self):
        c = [x.strip().upper() for x in re.split(r"[\s,;]+", self.ctry.text()) if x.strip()]
        bad = [x for x in c if not re.fullmatch(r"[A-Z]{2}", x)]
        if bad:
            QMessageBox.warning(self, "Countries", "Two-letter country codes, e.g. DE,NL,FR - not: %s" % ", ".join(bad))
            return []
        return [",".join(c)] if c else []

    def rank(self):
        lists = self.chosen()
        if lists:
            self.act("Fastest mirrors", "mirrors-rank", self.count.value(), *lists, quick=False)

    def restore(self):
        lists = self.chosen()
        if lists:
            self.act("Restore the mirror lists", "mirrors-restore", *lists, quick=False)


# ============================================================ Install & update: pacman & keyring
class KeyringModule(Module):
    title, desc = "Pacman & keyring", "Refresh pacman, update or repair the signing keys, Chaotic-AUR, remove a stale lock, clean the cache"
    icons = (cci("keyring"), "dialog-password", "security-high")

    def build(self):
        self.state = QLabel()
        self.v.addWidget(self.state)
        grid = QGridLayout()
        actions = [
            ("Refresh the package databases", "view-refresh", "pacman -Syy: download the package lists again",
             lambda: self.act("Refresh the package databases", "db-refresh", quick=False)),
            ("Update the keyrings", "security-high", "newest archlinux / cachyos / chaotic keyrings + populate",
             lambda: self.act("Update the keyrings", "keyring-update", quick=False)),
            ("Enable / repair Chaotic-AUR", "network-server", "Chaotic-AUR key, chaotic-keyring + chaotic-mirrorlist, "
             "[chaotic-aur] in pacman.conf",
             lambda: self.act("Chaotic-AUR", "chaotic-aur-setup", quick=False)),
            ("Repair the keyring", cci("keyring"), "fixes \"invalid or corrupted package (PGP signature)\" and "
             "\"unknown trust\": a new keyring is made (init + populate), the old one is kept as a backup",
             self.reset),
            ("Refresh keys from the key servers", "download", "pacman-key --refresh-keys (takes a few minutes)",
             lambda: self.act("Refresh the keys", "keyring-refresh", quick=False)),
            ("Remove a stale pacman lock", "object-unlocked", "\"unable to lock database\" after a crash or power cut",
             lambda: self.act("Remove the lock", "pacman-unlock")),
            ("Clean the package cache", "edit-clear", "keep the two newest versions of each package, drop the rest",
             lambda: self.act("Clean the package cache", "cache-clean", quick=False)),
        ]
        for i, (t, ic, d, fn) in enumerate(actions):
            g = QGroupBox()
            gv = QVBoxLayout(g)
            gv.addWidget(button(t, ic, fn))
            lab = QLabel(d)
            lab.setWordWrap(True)
            gv.addWidget(lab)
            grid.addWidget(g, i // 2, i % 2)
        self.v.addLayout(grid)
        self.v.addStretch(1)
        self.refresh()

    def refresh(self):
        info = dict(l.split("=", 1) for l in ro("pacman-info").splitlines() if "=" in l)
        chaotic = "on" if re.search(r"^\[chaotic-aur\]", read_file("/etc/pacman.conf"), re.M) else "off"
        self.state.setText("Keys: <b>%s</b> &nbsp; keyrings: <b>%s</b> &nbsp; Chaotic-AUR: <b>%s</b> &nbsp; lock: <b>%s</b>%s &nbsp; package cache: <b>%s</b>" % (
            info.get("keys", "?"), info.get("keyrings", "?"), chaotic, info.get("lock", "?"),
            " (pacman is running)" if info.get("busy") == "yes" else "", info.get("cache", "?")))

    def reset(self):
        if QMessageBox.question(self, "Repair the keyring", "Make a new pacman keyring? The old one is kept as a backup "
                                "in /etc/pacman.d.") == QMessageBox.StandardButton.Yes:
            self.act("Repair the keyring", "keyring-reset", quick=False)


# ============================================================ Install & update: Flatpak
FLATSEAL = "com.github.tchx84.Flatseal"


class GamingModule(Module):
    title, desc = "Gaming", "Steam, Proton, Wine, Lutris, MangoHud, gamescope and the 32-bit drivers - one click"
    icons = (cci("gaming"), "input-gaming", "applications-games")
    PARTS = ("steam", "lutris", "wine", "gamescope", "mangohud", "lib32-mesa")

    def build(self):
        self.state = QLabel()
        self.v.addWidget(self.state)
        self.v.addLayout(hbox(
            button("Install the gaming set", "download", self.install),
            button("Remove the gaming set", "edit-delete", self.remove)))
        self.eacst = QLabel()
        self.v.addWidget(self.eacst)
        self.v.addLayout(hbox(
            button("Install the anti-cheat (EAC) kernel", "security-high", self.eac),
            button("Set it up (eac-setup)", "configure", lambda: open_terminal(
                ["sh", "-c", "sudo eac-setup; sudo eac-status; read -rp 'Enter to close ' _"]) if have("eac-setup")
                else self.missing("cachyos-settings")),
            button("EAC status", "dialog-information", lambda: open_terminal(
                ["sh", "-c", "sudo eac-status; read -rp 'Enter to close ' _"]) if have("eac-status")
                else self.missing("cachyos-settings"))))
        self.v.addWidget(note(
            "<b>Anti-cheat kernel</b> (<tt>linux-cachyos-eac</tt>, signed with the CachyOS key) for games whose Easy Anti-Cheat "
            "checks the kernel: an extra boot entry, the other kernels stay. Its NVIDIA and ZFS modules come prebuilt "
            "(DKMS does not work with it). It needs Secure Boot, a TPM 2.0 and the IOMMU on; <tt>eac-setup</tt> sets up the "
            "signed boot chain (systemd-boot, Limine, rEFInd; GRUB experimental), <tt>eac-status</tt> checks it. Read "
            "<a href='https://wiki.cachyos.org/configuration/easy_anti_cheat/'>the CachyOS wiki</a> first - above all with "
            "BitLocker or a disk unlocked by the TPM."))
        self.v.addWidget(note(
            "<b>What it installs</b> (from the internet, about 1.5 GB to download): Steam, Proton "
            "(<tt>proton-cachyos-native</tt>), Wine with Mono and Gecko, winetricks, protontricks, Lutris, GameMode, "
            "MangoHud + GOverlay, gamescope, vkBasalt, umu-launcher, Faugus Launcher, controller tools (AntiMicroX), and the 32-bit Mesa / Vulkan "
            "drivers for AMD and Intel. On PCs with the NVIDIA driver also the 32-bit NVIDIA driver and OpenCL, at "
            "exactly the version of the installed driver."))
        self.v.addWidget(note(
            "Some 32-bit packages of Arch [multilib] need one exact version of a system library (for example "
            "<tt>libffi</tt>) that differs from CachyOS's optimised rebuild - the installer then takes that version "
            "from the repository that has it, automatically. If an update later stops on such a version lock, it "
            "clears up as soon as Arch publishes the matching 32-bit package."))
        self.v.addStretch(1)
        self.refresh()

    def refresh(self):
        have_ = [p for p in self.PARTS if installed(p)]
        nv = installed("nvidia-utils")
        if len(have_) == len(self.PARTS):
            txt = "Gaming set: <b>installed</b>"
        elif have_:
            txt = "Gaming set: <b>partly installed</b> (%s) - Install completes it" % ", ".join(have_)
        else:
            txt = "Gaming set: <b>not installed</b>"
        if nv:
            txt += " &nbsp; NVIDIA 32-bit driver: <b>%s</b>" % ("installed" if installed("lib32-nvidia-utils") else "not installed")
        self.state.setText(txt)
        self.eacst.setText("Anti-cheat kernel: <b>%s</b>" % ("installed" if installed("linux-cachyos-eac") else "not installed"))

    def eac(self):
        if QMessageBox.question(
                self, "Anti-cheat kernel",
                "Install linux-cachyos-eac, the CachyOS signing key and its prebuilt modules?\n\n"
                "Afterwards \"Set it up (eac-setup)\" turns on the signed boot chain - Secure Boot, TPM 2.0 "
                "and IOMMU needed. With BitLocker or a TPM-unlocked disk read the CachyOS wiki first.") \
                == QMessageBox.StandardButton.Yes:
            self.act("Install the anti-cheat kernel", "eac", "install", quick=False)

    def missing(self, pkg):
        if QMessageBox.question(self, pkg, "%s is not installed. Install it now?" % pkg) == QMessageBox.StandardButton.Yes:
            self.act("Install %s" % pkg, "pkg-install", pkg, quick=False)

    AUR_ONLY = ("umu-launcher", "faugus-launcher")

    def install(self):
        self.act("Install the gaming set", "gaming", "install", quick=False)
        # launchers that no repository has: built from the AUR with paru, as the user, in a terminal
        miss = [p for p in self.AUR_ONLY if not installed(p) and not installed(p + "-git")]
        if miss and have("paru") and QMessageBox.question(
                self, "Gaming set", "%s %s not in the repositories. Build %s from the AUR now (paru, in a terminal)?" % (
                    ", ".join(miss), "is" if len(miss) == 1 else "are", "it" if len(miss) == 1 else "them")) \
                == QMessageBox.StandardButton.Yes:
            open_terminal(["sh", "-c", "paru -S --needed %s; read -rp 'Enter to close ' _" % " ".join(miss)])

    def remove(self):
        if QMessageBox.question(self, "Remove the gaming set",
                                "Remove Steam, Proton, Wine, Lutris, MangoHud, gamescope and the 32-bit drivers?\n"
                                "Your games and their settings in your home folder stay.") == QMessageBox.StandardButton.Yes:
            self.act("Remove the gaming set", "gaming", "remove", quick=False)


class FlatpakModule(Module):
    title, desc = "Flatpak permissions", "What Flatpak apps may use (files, devices, network) with Flatseal; manage apps"
    icons = (cci("flatpak"), FLATSEAL, "flatpak-discover")

    def build(self):
        self.state = QLabel()
        self.v.addWidget(self.state)
        self.v.addLayout(hbox(button("Open Flatseal (app permissions)", FLATSEAL, self.flatseal),
                              button("Update all apps", cci("updates"), lambda: self.act("Update Flatpak apps", "flatpak-update", quick=False)),
                              button("Repair Flatpak", "tools-check-spelling", lambda: self.act("Repair Flatpak", "flatpak-repair", quick=False))))
        self.t = table(["App", "ID", "Version", "Installed for"], 0)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(button("Show permissions", "documentation", self.perms),
                              button("Reset permission changes", "edit-undo", self.reset),
                              button("Remove app", "edit-delete", self.remove)))
        self.refresh()

    def flatseal_installed(self):
        return any(r[1] == FLATSEAL for r in self.apps)

    def refresh(self):
        self.apps = []
        if have("flatpak"):
            for scope, runner in (("--system", sh), ("--user", sh_user)):
                for l in runner(["flatpak", "list", scope, "--app", "--columns=name,application,version"])[1].splitlines():
                    p = l.split("\t")
                    if len(p) >= 2 and "." in p[1]:
                        self.apps.append([p[0], p[1], p[2] if len(p) > 2 else "", scope[2:]])
        fill(self.t, self.apps)
        self.state.setText("%d Flatpak apps. Flatseal: <b>%s</b>" % (
            len(self.apps), "installed" if self.flatseal_installed() else "not installed") if have("flatpak")
            else "Flatpak is not installed.")

    def flatseal(self):
        if not self.flatseal_installed():
            if QMessageBox.question(self, "Flatseal", "Flatseal is not installed. Install it from Flathub now?") \
                    != QMessageBox.StandardButton.Yes:
                return
            self.act("Install Flatseal", "flatpak-install", FLATSEAL, quick=False)
            if not self.flatseal_installed():
                return
        as_user(["flatpak", "run", FLATSEAL])

    def sel(self):
        r = self.t.currentRow()
        return (self.t.item(r, 1).text(), self.t.item(r, 3).text()) if r >= 0 else (None, None)

    def perms(self):
        app, scope = self.sel()
        if app:
            txt = sh_user(["flatpak", "info", "--" + scope, "--show-permissions", app])[1]
            QMessageBox.information(self, app, txt or "no special permissions")

    def reset(self):
        app, scope = self.sel()
        if not app:
            return
        if scope == "system":
            self.act("Reset %s" % app, "flatpak-reset", app)
        sh_user(["flatpak", "override", "--user", "--reset", app])
        self.refresh()

    def remove(self):
        app, scope = self.sel()
        if not app or QMessageBox.question(self, "Remove", "Remove %s?" % app) != QMessageBox.StandardButton.Yes:
            return
        if scope == "system":
            self.act("Remove %s" % app, "flatpak-remove", app, quick=False)
        else:
            sh_user(["flatpak", "uninstall", "--user", "-y", "--noninteractive", app], timeout=300)
            self.refresh()


# ============================================================ Services: remote access (SSH, RDP, VNC)
def system_users():
    return [u.pw_name for u in sorted(pwd.getpwall(), key=lambda x: x.pw_uid) if 1000 <= u.pw_uid < 60000]


class RemoteModule(Module):
    title, desc = "Remote access", "SSH, remote desktop (RDP) and VNC: settings, on / off (all off by default)"
    icons = (cci("remote"), "krdc", "network-server")

    def build(self):
        tabs = QTabWidget()
        self.v.addWidget(tabs)
        # SSH
        w = QWidget(); v = QVBoxLayout(w)
        self.sshbox = service_box(self, "sshd", "SSH service (secure shell, terminal logins)")
        v.addWidget(self.sshbox)
        g = QGroupBox("SSH settings"); f = QFormLayout(g)
        self.port = QSpinBox(); self.port.setRange(1, 65535); self.port.setValue(22)
        self.root = QComboBox(); self.root.addItems(["no", "prohibit-password", "yes"])
        self.pw = QCheckBox("Allow logins with a password (otherwise only with SSH keys)")
        self.fw = QCheckBox("Open the port in the firewall")
        f.addRow("Port", self.port); f.addRow("Root login", self.root); f.addRow("", self.pw); f.addRow("", self.fw)
        f.addRow("", hbox(button("Apply", "dialog-ok-apply", self.apply_ssh)))
        v.addWidget(g); v.addStretch(1)
        tabs.addTab(w, icon(cci("ssh"), "utilities-terminal"), "SSH")
        # RDP
        w = QWidget(); v = QVBoxLayout(w)
        self.rdpbox = service_box(self, "xrdp", "RDP server (xrdp): Windows Remote Desktop, Remmina, KRDC")
        v.addWidget(self.rdpbox)
        g = QGroupBox("RDP settings"); f = QFormLayout(g)
        self.rdpport = QSpinBox(); self.rdpport.setRange(1, 65535); self.rdpport.setValue(3389)
        f.addRow("Port", self.rdpport)
        f.addRow("", hbox(button("Turn on with these settings", "media-playback-start", self.rdp_on),
                          button("Turn off", "media-playback-stop", lambda: self.act("RDP off", "rdp-setup", "off"))))
        v.addWidget(g)
        v.addWidget(note("Users log in with their own account and get their own X11 desktop session (the first of "
                         "Xfce, MATE, Cinnamon, Budgie, LXQt ... that is installed, IceWM otherwise). To share the screen "
                         "you are using right now, use KDE's desktop sharing (KRdp)."))
        v.addLayout(hbox(button("KDE desktop sharing (RDP) ...", "krdc",
                                self.open_krdp)))
        v.addStretch(1)
        tabs.addTab(w, icon("krdc", "preferences-desktop-remote-desktop"), "RDP")
        # VNC
        w = QWidget(); v = QVBoxLayout(w)
        self.vncbox = service_box(self, "vncsession-1", "VNC session :1 (TigerVNC, port 5901)")
        v.addWidget(self.vncbox)
        g = QGroupBox("VNC settings"); f = QFormLayout(g)
        self.vncuser = QComboBox(); self.vncuser.addItems(system_users() or [USER]); self.vncuser.setCurrentText(USER)
        self.geom = QComboBox(); self.geom.setEditable(True)
        self.geom.addItems(["1920x1080", "2560x1440", "1680x1050", "1600x900", "1366x768", "1280x800", "1280x720"])
        f.addRow("Session of user", self.vncuser); f.addRow("Screen size", self.geom)
        f.addRow("", hbox(button("Turn on with these settings", "media-playback-start", self.vnc_on),
                          button("Turn off", "media-playback-stop", lambda: self.act("VNC off", "vnc-setup", "off"))))
        v.addWidget(g)
        v.addWidget(note("Login with the user's own password, encrypted (TLS). To share the screen you are using now, "
                         "use Krfb (KDE desktop sharing)."))
        v.addLayout(hbox(button("Krfb desktop sharing ...", "krfb", lambda: launch(["krfb"]))))
        v.addStretch(1)
        tabs.addTab(w, icon("preferences-desktop-remote-desktop", "krfb"), "VNC")
        # all at once
        w = QWidget(); v = QVBoxLayout(w)
        v.addWidget(note("Turns on SSH, RDP and the VNC session for %s and opens their ports in the firewall." % USER))
        v.addLayout(hbox(button("Turn on SSH, RDP and VNC", "krdc", lambda: self.act("Remote access", "remote-access", USER, quick=False))))
        v.addStretch(1)
        tabs.addTab(w, icon("network-connect"), "Everything")
        self.refresh()

    def refresh(self):
        for b in (self.sshbox, self.rdpbox, self.vncbox):
            b.update_state()
        conf = read_file("/etc/ssh/sshd_config.d/40-%s-control-center.conf" % ID) or read_file("/etc/ssh/sshd_config")
        m = re.search(r"^\s*Port\s+(\d+)", conf, re.M)
        self.port.setValue(int(m.group(1)) if m else 22)
        m = re.search(r"^\s*PermitRootLogin\s+(\S+)", conf, re.M)
        self.root.setCurrentText(m.group(1) if m else "no")
        m = re.search(r"^\s*PasswordAuthentication\s+(\S+)", conf, re.M)
        self.pw.setChecked(not m or m.group(1) == "yes")
        m = re.search(r"^port=(\d+)", read_file("/etc/xrdp/xrdp.ini"), re.M)
        self.rdpport.setValue(int(m.group(1)) if m else 3389)
        u = read_file("/etc/%s/vnc-user" % ID).strip()
        if u:
            self.vncuser.setCurrentText(u)
        m = re.search(r"^geometry=(\S+)", read_file("/etc/tigervnc/vncserver-config-defaults"), re.M)
        if m:
            self.geom.setCurrentText(m.group(1))

    def apply_ssh(self):
        if not os.path.exists("/usr/bin/sshd"):
            self.act("Install OpenSSH", "pkg-install", "openssh", quick=False)
        self.act("SSH settings", "ssh-config", self.port.value(), self.root.currentText(),
                 "yes" if self.pw.isChecked() else "no", quick=False)
        if self.fw.isChecked():
            self.act("Open port %d/tcp" % self.port.value(), "fw-add-port", "%d/tcp" % self.port.value())

    def rdp_on(self):
        self.act("RDP on", "rdp-setup", "on", self.rdpport.value(), quick=False)

    def vnc_on(self):
        self.act("VNC on", "vnc-setup", "on", self.vncuser.currentText(), self.geom.currentText().strip(), quick=False)


# ============================================================ Services: Samba

    def open_krdp(self):
        kcm = "/usr/lib/qt6/plugins/plasma/kcms/systemsettings/kcm_krdpserver.so"
        if not os.path.exists(kcm) and not installed("krdp"):
            if QMessageBox.question(self, "KRdp", "KDE desktop sharing (krdp) is not installed. Install it now?") \
                    == QMessageBox.StandardButton.Yes:
                self.act("Install krdp", "pkg-install", "krdp", quick=False)
            if not installed("krdp"):
                return
        launch(["kcmshell6", "kcm_krdpserver"], ["systemsettings", "kcm_krdpserver"])


def samba_service(kind="smbd"):
    names = {"smbd": ("smb", "smbd"), "nmbd": ("nmb", "nmbd")}[kind]
    return next((n for n in names if unit_exists(n)), names[0])


def samba_shares():
    shares, cur = [], None
    for l in read_file("/etc/samba/smb.conf").splitlines():
        l = l.strip()
        if not l or l[0] in "#;":
            continue
        m = re.match(r"^\[(.+)\]$", l)
        if m:
            cur = {"name": m.group(1)} if m.group(1).lower() not in ("global", "homes", "printers", "print$") else None
            if cur:
                shares.append(cur)
            continue
        if cur is not None and "=" in l:
            k, v = [x.strip() for x in l.split("=", 1)]
            cur[k.lower()] = v
    return shares


class SambaModule(Module):
    title, desc = "Samba (file sharing)", "smb.conf, shared folders and Samba users - for Windows, macOS and Linux computers"
    icons = (cci("samba"), "folder-remote", "network-workgroup")

    def build(self):
        self.svc = service_box(self, samba_service(), "Samba file server")
        self.v.addWidget(self.svc)
        self.conf_status = QLabel()
        self.v.addWidget(self.conf_status)
        g = QGroupBox("Configuration (/etc/samba/smb.conf)")
        gf = QFormLayout(g)
        self.wg = QLineEdit("WORKGROUP")
        self.srv_str = QLineEdit("%s Samba Server" % NAME)
        self.homes_chk = QCheckBox("Share the users' home folders ([homes], login with the Samba password)")
        self.homes_chk.setChecked(True)
        gf.addRow("Workgroup:", self.wg)
        gf.addRow("Server description:", self.srv_str)
        gf.addRow("", self.homes_chk)
        gf.addRow("", hbox(
            button("Set up / turn on", "media-playback-start", self.setup),
            button("New default smb.conf", "document-new", self.regen_conf,
                   "the current /etc/samba/smb.conf is kept as smb.conf.bak"),
            button("Edit smb.conf ...", "document-edit", self.edit_conf),
            button("Turn off", "media-playback-stop", lambda: self.act("Samba off", "smb-setup", "off"))))
        self.v.addWidget(g)
        self.v.addWidget(QLabel("<b>Shared folders</b>"))
        self.t = table(["Share", "Folder", "Writable", "Guests", "Comment"], 1)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(button("Share a folder ...", "folder-new", self.add), button("Stop sharing", "edit-delete", self.delete)))
        self.v.addWidget(QLabel("<b>Samba users</b> (system users with a Samba password)"))
        self.users = QListWidget(); self.users.setMaximumHeight(110)
        self.v.addWidget(self.users)
        self.v.addLayout(hbox(button("Add user / set password ...", "dialog-password", self.passwd),
                              button("Remove user", "list-remove-user", self.deluser)))
        self.v.addWidget(note("Computers on the network open <tt>\\\\%s</tt> (Windows) or <tt>smb://%s</tt>. "
                              "Shares without guests ask for a Samba user and password. The firewall opens the Samba ports."
                              % (socket.gethostname(), socket.gethostname())))
        self.refresh()

    def refresh(self):
        self.svc.update_state()
        conf = read_file("/etc/samba/smb.conf")
        self.conf_status.setText("<tt>/etc/samba/smb.conf</tt>: <b>%s</b>" % (
            "present" if conf.strip() else "missing or empty - <i>Set up / turn on</i> creates it"))
        m = re.search(r"^\s*workgroup\s*=\s*(\S+)", conf, re.M | re.I)
        if m:
            self.wg.setText(m.group(1))
        m = re.search(r"^\s*server string\s*=\s*(.+)$", conf, re.M | re.I)
        if m:
            self.srv_str.setText(m.group(1).strip())
        if conf.strip():
            self.homes_chk.setChecked(re.search(r"^\s*\[homes\]", conf, re.M | re.I) is not None)
        fill(self.t, [[s["name"], s.get("path", ""), "no" if s.get("read only", "yes") == "yes" or s.get("writable") == "no" else "yes",
                       s.get("guest ok", "no"), s.get("comment", "")] for s in samba_shares()])
        self.users.clear()
        self.users.addItems([u for u in ro("smb-users").splitlines() if u.strip()])

    def smb_args(self, regen):
        srv = re.sub(r"[^A-Za-z0-9 ._()-]", "", self.srv_str.text().strip())[:64] or "%s Samba Server" % NAME
        return ("on", self.wg.text().strip() or "WORKGROUP", srv, "1" if self.homes_chk.isChecked() else "0", regen)

    def setup(self):
        self.act("Samba", "smb-setup", *self.smb_args("0"), quick=False)

    def regen_conf(self):
        if os.path.exists("/etc/samba/smb.conf") and QMessageBox.question(
                self, "New smb.conf", "Save the current /etc/samba/smb.conf as smb.conf.bak and create a new default "
                "configuration (your shared folders are removed from it)?") != QMessageBox.StandardButton.Yes:
            return
        self.act("New smb.conf", "smb-setup", *self.smb_args("1"), quick=False)

    def edit_conf(self):
        if not read_file("/etc/samba/smb.conf").strip():
            self.setup()
            return
        d = QDialog(self)
        d.setWindowTitle("Edit /etc/samba/smb.conf")
        d.resize(760, 540)
        dv = QVBoxLayout(d)
        ed = QPlainTextEdit(read_file("/etc/samba/smb.conf"))
        ed.setFont(QFont("monospace"))
        dv.addWidget(ed)
        dv.addWidget(note("Saved only when <tt>testparm</tt> accepts it; the previous file is kept as <tt>smb.conf.bak</tt>."))
        bb = QDialogButtonBox(QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Cancel)
        bb.accepted.connect(d.accept)
        bb.rejected.connect(d.reject)
        dv.addWidget(bb)
        if d.exec() == QDialog.DialogCode.Accepted:
            self.act("Save smb.conf", "smb-conf-write", stdin=ed.toPlainText(), quick=False)

    def add(self):
        d = QDialog(self); d.setWindowTitle("Share a folder"); f = QFormLayout(d)
        name, path, comment = QLineEdit(), QLineEdit(), QLineEdit()
        browse = button("Choose ...", "document-open-folder", lambda: path.setText(
            QFileDialog.getExistingDirectory(d, "Folder to share", path.text() or UHOME) or path.text()))
        wr = QCheckBox("Others may change files"); guest = QCheckBox("Guests without a password")
        f.addRow("Share name", name); f.addRow("Folder", hbox(path, browse, stretch_end=False)); f.addRow("Comment", comment)
        f.addRow("", wr); f.addRow("", guest)
        bb = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        bb.accepted.connect(d.accept); bb.rejected.connect(d.reject); f.addRow(bb)
        if d.exec() == QDialog.DialogCode.Accepted and name.text().strip() and path.text().strip():
            if not os.path.exists("/etc/samba/smb.conf"):
                self.setup()
            self.act("Share %s" % name.text(), "smb-share-add", name.text().strip(), path.text().strip(),
                     "yes" if wr.isChecked() else "no", "yes" if guest.isChecked() else "no", comment.text().strip())

    def delete(self):
        n = selected(self.t)
        if n:
            self.act("Stop sharing %s" % n, "smb-share-del", n)

    def passwd(self):
        u, ok = QInputDialog.getItem(self, "Samba user", "User:", system_users() or [USER], 0, False)
        if not ok:
            return
        p, ok = QInputDialog.getText(self, "Samba password", "Samba password for %s:" % u, QLineEdit.EchoMode.Password)
        if ok and p:
            self.act("Samba user %s" % u, "smb-passwd", u, stdin=p)

    def deluser(self):
        it = self.users.currentItem()
        if it:
            self.act("Remove Samba user", "smb-user-del", it.text())


# ============================================================ System: snapshots, recovery, backups
class SnapshotsModule(Module):
    title, desc = "Snapshots, backup & recovery", "Snapper snapshots (btrfs), restore, backups for any file system, ZFS, recovery boot entries"
    icons = (cci("snapshots"), "timeshift", "document-revert")

    def build(self):
        self.rootfs = out(["findmnt", "-n", "-o", "FSTYPE", "/"])
        tabs = QTabWidget(); self.v.addWidget(tabs)
        # --- snapper
        w = QWidget(); v = QVBoxLayout(w)
        self.snapstate = QLabel(); v.addWidget(self.snapstate)
        self.snaps = table(["#", "Type", "Date", "Description"], 3)
        v.addWidget(self.snaps)
        v.addLayout(hbox(button("Create snapshot ...", "list-add", self.snap_create), button("Delete", "edit-delete", self.snap_delete),
                         button("Changes since ...", "document-preview", self.snap_status),
                         button("Restore system files ...", "document-revert", self.snap_undo)))
        g = QGroupBox("Automatic snapshots (timeline)"); gl = QHBoxLayout(g)
        self.tl_on = QCheckBox("On"); gl.addWidget(self.tl_on)
        self.lim = {}
        for k, lab in (("HOURLY", "hourly"), ("DAILY", "daily"), ("WEEKLY", "weekly"), ("MONTHLY", "monthly")):
            sp = QSpinBox(); sp.setRange(0, 99); self.lim[k] = sp
            gl.addWidget(QLabel("keep %s:" % lab)); gl.addWidget(sp)
        gl.addWidget(button("Apply", "dialog-ok-apply", self.snap_config)); gl.addStretch(1)
        v.addWidget(g)
        v.addLayout(hbox(button("Set up snapper", "configure", lambda: self.act("Snapper", "snap-setup", quick=False)),
                         button("Btrfs Assistant", "btrfs-assistant", lambda: launch(["btrfs-assistant-launcher"], ["btrfs-assistant"], root=True))))
        v.addWidget(note("A snapshot is an instant copy of the system (not of /home). <b>Restore system files</b> puts every "
                         "file changed since that snapshot back (a safety snapshot is made first) - reboot afterwards. "
                         "To <b>boot</b> an older state without changing anything, pick it in the boot menu under "
                         "<i>%s snapshots</i> (grub-btrfs)." % NAME))
        tabs.addTab(w, icon(cci("snapshots")), "Snapshots (btrfs)")
        # --- backups (any file system)
        w = QWidget(); v = QVBoxLayout(w)
        v.addWidget(note("Works on every file system (ext4, xfs, btrfs, f2fs ...): a full copy of the system to another disk or "
                         "folder with <b>rsync</b>; later backups only copy what changed (unchanged files are hard links)."))
        self.dest = QLineEdit("/mnt/backup")
        v.addLayout(hbox(QLabel("Backup disk / folder:"), self.dest,
                         button("Choose ...", "document-open-folder", lambda: self.dest.setText(
                             QFileDialog.getExistingDirectory(self, "Backup folder", self.dest.text()) or self.dest.text())),
                         button("List", "view-refresh", self.list_backups), stretch_end=False))
        self.backups = QListWidget(); v.addWidget(self.backups)
        v.addLayout(hbox(button("Back up now", "document-save", self.backup),
                         button("Preview restore", "document-preview", lambda: self.restore(True)),
                         button("Restore ...", "document-revert", lambda: self.restore(False))))
        v.addWidget(note("Restoring replaces the system files - best from the %s live USB stick (mount the system on /mnt "
                         "and run <tt>rsync -aAXH --delete BACKUP/ /mnt/</tt>). <b>Timeshift</b> offers scheduled rsync "
                         "or btrfs snapshots with its own restore tool:" % NAME))
        v.addLayout(hbox(button("Timeshift", "timeshift", self.timeshift)))
        tabs.addTab(w, icon("document-save"), "Backup (any file system)")
        # --- ZFS
        if have("zfs"):
            w = QWidget(); v = QVBoxLayout(w)
            self.zsnaps = table(["Snapshot", "Used", "Created"], 0); v.addWidget(self.zsnaps)
            self.zds = QComboBox(); self.zname = QLineEdit(); self.zname.setPlaceholderText("snapshot name, e.g. before-update")
            v.addLayout(hbox(self.zds, self.zname, button("Create", "list-add", self.zfs_snap), stretch_end=False))
            v.addLayout(hbox(button("Roll back to snapshot ...", "document-revert", lambda: self.zfs_act("zfs-rollback")),
                             button("Destroy snapshot", "edit-delete", lambda: self.zfs_act("zfs-destroy"))))
            tabs.addTab(w, icon("drive-harddisk"), "ZFS")
        # --- recovery boot entries
        w = QWidget(); v = QVBoxLayout(w)
        self.recstate = QLabel(); v.addWidget(self.recstate)
        v.addWidget(note("Recovery entries in the boot menu: a <i>recovery mode</i> (single user, text console) and the "
                         "<i>fallback initramfs</i> (all drivers, for when a new kernel or driver does not start)."))
        v.addLayout(hbox(button("Recovery entries on", "go-up", lambda: self.act("Recovery entries", "recovery-entries", "on", quick=False)),
                         button("Recovery entries off", "go-down", lambda: self.act("Recovery entries", "recovery-entries", "off", quick=False))))
        v.addWidget(note("Rescue system: the %s live USB stick (Arch / CachyOS tools, chroot with <tt>arch-chroot</tt>)." % NAME))
        v.addStretch(1)
        tabs.addTab(w, icon("system-reboot"), "Recovery")
        self.refresh()

    def refresh(self):
        cfg = read_file("/etc/snapper/configs/root")
        if self.rootfs != "btrfs":
            self.snapstate.setText("The root file system is <b>%s</b> - snapshots need btrfs. Use the backup tab." % self.rootfs)
        elif not cfg:
            self.snapstate.setText("Snapper is not set up for / yet.")
        else:
            self.snapstate.setText("Snapper: <b>on</b> for / (btrfs)")
        rows = []
        for l in ro("snap-list").splitlines():
            p = [x.strip() for x in l.split("|")]
            if len(p) >= 4 and p[0].isdigit():
                rows.append([QTableWidgetItem(p[0]), p[1], p[2], p[3]])
        fill(self.snaps, rows)
        self.tl_on.setChecked(re.search(r'^TIMELINE_CREATE="yes"', cfg, re.M) is not None)
        for k, sp in self.lim.items():
            m = re.search(r'^TIMELINE_LIMIT_%s="(\d+)' % k, cfg, re.M)
            sp.setValue(int(m.group(1)) if m else 0)
        g = read_file("/etc/default/grub")
        rec = re.search(r"^GRUB_DISABLE_RECOVERY=(\S+)", g, re.M)
        fb = any("fallback" in read_file(os.path.join("/etc/mkinitcpio.d", f))
                 for f in (os.listdir("/etc/mkinitcpio.d") if os.path.isdir("/etc/mkinitcpio.d") else []))
        self.recstate.setText("GRUB recovery entries: <b>%s</b> &nbsp; fallback initramfs: <b>%s</b>" % (
            "off" if rec and rec.group(1).strip('"') in ("true", "y") else "on", "on" if fb else "off"))
        if have("zfs"):
            snaps, ds, part = [], [], 0
            for l in ro("zfs-list").splitlines():
                if l.strip() == "---":
                    part = 1; continue
                s = l.split()
                if not s or s[0] == "NAME":
                    continue
                if part == 0:
                    snaps.append([s[0], s[1] if len(s) > 1 else "", " ".join(s[2:])])
                else:
                    ds.append(s[0])
            fill(self.zsnaps, snaps)
            self.zds.clear(); self.zds.addItems(ds)

    def snap_sel(self):
        n = selected(self.snaps)
        if not n:
            QMessageBox.information(self, "Snapshots", "Choose a snapshot first.")
        return n

    def snap_create(self):
        d, ok = QInputDialog.getText(self, "Snapshot", "Description:", text="manual snapshot")
        if ok:
            self.act("Create snapshot", "snap-create", d.strip() or "manual")

    def snap_delete(self):
        n = self.snap_sel()
        if n and QMessageBox.question(self, "Delete", "Delete snapshot %s?" % n) == QMessageBox.StandardButton.Yes:
            self.act("Delete snapshot %s" % n, "snap-delete", n)

    def snap_status(self):
        n = self.snap_sel()
        if n:
            run(self, "Changes since snapshot %s" % n, "snap-status", n)

    def snap_undo(self):
        n = self.snap_sel()
        if n and QMessageBox.warning(self, "Restore", "Put every system file changed since snapshot %s back to that state?\n"
                                     "(/home is not touched; a safety snapshot is made first.)" % n,
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No) == QMessageBox.StandardButton.Yes:
            self.act("Restore snapshot %s" % n, "snap-undo", n, quick=False)

    def snap_config(self):
        self.act("Timeline", "snap-config", "TIMELINE_CREATE", "yes" if self.tl_on.isChecked() else "no")
        for k, sp in self.lim.items():
            self.act("Timeline", "snap-config", "TIMELINE_LIMIT_" + k, sp.value())

    def list_backups(self):
        self.backups.clear()
        d = self.dest.text().strip()
        if os.path.isdir(d):
            self.backups.addItems(sorted((x for x in os.listdir(d) if x.startswith("%s-backup-" % ID)), reverse=True))

    def backup(self):
        d = self.dest.text().strip()
        if not os.path.isdir(d):
            QMessageBox.warning(self, "Backup", "%s is not a folder (mount the backup disk first)." % d)
            return
        if os.stat(d).st_dev == os.stat("/").st_dev and QMessageBox.question(
                self, "Backup", "%s is on the system disk itself - a backup there does not help when the disk fails. "
                "Continue?" % d) != QMessageBox.StandardButton.Yes:
            return
        self.act("Backup", "backup-create", d, quick=False)
        self.list_backups()

    def restore(self, dry):
        it = self.backups.currentItem()
        if not it:
            QMessageBox.information(self, "Restore", "Choose a backup in the list (press List first).")
            return
        src = os.path.join(self.dest.text().strip(), it.text())
        if not dry and QMessageBox.warning(self, "Restore", "Replace the running system with %s?\nFiles created since then are "
                                           "deleted. Reboot afterwards." % src,
                                           QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No) != QMessageBox.StandardButton.Yes:
            return
        self.act("Restore" + (" (preview)" if dry else ""), "backup-restore", src, *(["dry"] if dry else []), quick=False)

    def timeshift(self):
        if not launch(["timeshift-launcher"], ["timeshift-gtk"], root=True):
            if QMessageBox.question(self, "Timeshift", "Timeshift is not installed. Install it now?") == QMessageBox.StandardButton.Yes:
                self.act("Install Timeshift", "pkg-install", "timeshift", quick=False)

    def zfs_snap(self):
        if self.zds.currentText() and self.zname.text().strip():
            self.act("ZFS snapshot", "zfs-snap", self.zds.currentText(), self.zname.text().strip())

    def zfs_act(self, cmd):
        s = selected(self.zsnaps)
        if s and QMessageBox.question(self, "ZFS", "%s %s?" % ("Roll back to" if cmd == "zfs-rollback" else "Destroy", s)) \
                == QMessageBox.StandardButton.Yes:
            self.act(cmd, cmd, s, quick=False)


# ============================================================ System: boot check
KNOWN_MESSAGES = [
    (r"ACPI (BIOS )?Error|ACPI Warning|AE_AML|AE_NOT_FOUND|hpet_acpi_probe", "firmware (BIOS) bug - harmless, only a BIOS update removes it"),
    (r"SGX disabled|TDX not supported|MDS CPU bug|MMIO Stale Data|VMSCAPE|Spectre|RETBleed|SMT on", "CPU security notice - mitigations are active"),
    (r"i8042", "PS/2 controller notice - matters only when the keyboard or touchpad does not work"),
    (r"dummy regulator|couldn't find an input interrupt endpoint|GUID not found", "driver notice for a device part this computer lacks - harmless"),
    (r"can't disable ASPM|LE Coded PHY|old NGUID|wireless extensions", "driver notice - harmless"),
    (r"Downshift occurred|check cabling", "Ethernet runs slower than it should - try another cable or port"),
    (r"dma error", "sound chip power saving - harmless unless you hear clicks (Control Center: snd_hda power_save=0)"),
    (r"i2c timeout|ucsi_ccg", "NVIDIA GPU USB-C controller - blacklist i2c_nvidia_gpu and ucsi_ccg on laptops"),
    (r"I/O error|device offline|Buffer I/O", "disk or USB stick read/write error - unplugged stick, or check the disk (File system check)"),
    (r"Out of memory|oom", "a program was stopped because the memory ran out (more swap / zram helps)"),
    (r"segfault", "a program crashed"),
    (r"firmware.*failed|Direct firmware load", "missing firmware for a device (linux-firmware, sof-firmware)"),
]


def explain(msg):
    for rx, txt in KNOWN_MESSAGES:
        if re.search(rx, msg, re.I):
            return txt
    return ""


class BootCheckModule(Module):
    title, desc = "Boot & service check", "Failed systemd units, kernel errors and warnings of this boot, journal errors - explained"
    icons = (cci("bootcheck"), "dialog-warning", "system-reboot")

    def build(self):
        self.state = QLabel("Checking ...")
        self.v.addWidget(self.state)
        tabs = QTabWidget(); self.v.addWidget(tabs)
        self.failed = table(["Service", "State"], 0); tabs.addTab(self.failed, icon("emblem-error"), "Failed services")
        self.kmsg = table(["Message", "What it means"], 0); tabs.addTab(self.kmsg, icon("dialog-warning"), "Kernel (this boot)")
        self.logs = table(["Unit", "Message"], 1); tabs.addTab(self.logs, icon("text-x-log"), "Journal (this boot)")
        self.v.addLayout(hbox(button("Restart service", "view-refresh", self.restart),
                              button("Save report ...", "document-save", self.save)))
        self.raw = ""
        self.refresh()

    def refresh(self):
        self.state.setText("Checking ...")
        background(self, lambda: ro("boot-check"), self.show_result)

    def show_result(self, txt):
        if isinstance(txt, Exception):
            txt = ""
        self.raw = txt
        sec, data = None, {"failed": [], "dmesg": [], "logs": []}
        for l in txt.splitlines():
            if l.startswith("### "):
                sec = l[4:].strip(); continue
            if sec in data and l.strip():
                data[sec].append(l)
        fails = []
        for l in data["failed"]:
            p = l.split(None, 4)
            fails.append([p[0], " ".join(p[2:4]) + (" - " + p[4] if len(p) > 4 else "")] if p else [l, ""])
        fill(self.failed, fails)
        km = []
        for l in data["dmesg"]:
            msg = re.sub(r"^\[[^\]]*\]\s*", "", l)
            km.append([msg, explain(msg)])
        fill(self.kmsg, km)
        fill(self.logs, [l.split("\t", 1) if "\t" in l else ["journal", l] for l in data["logs"]])
        unknown = sum(1 for r in km if not r[1])
        self.state.setText("<b>%d failed units</b>, %d kernel messages (%d explained as known / harmless), %d journal error lines" % (
            len(fails), len(km), len(km) - unknown, len(data["logs"])) if txt else "Could not read the boot state.")

    def restart(self):
        s = selected(self.failed)
        if s:
            self.act("Restart %s" % s, "svc-restart", s, quick=False)

    def save(self):
        path = os.path.join(UHOME, "%s-boot-report.txt" % ID)
        with open(path, "w") as f:
            f.write(self.raw)
        if ROOT:
            os.chown(path, UPW.pw_uid, UPW.pw_gid)
        QMessageBox.information(self, "Boot report", "Saved as %s" % path)


# ============================================================ System: file system check
class FsCheckModule(Module):
    title, desc = "File system check", "Check and repair disks and partitions (btrfs scrub, e2fsck, xfs_repair, fsck.vfat ...)"
    icons = (cci("fscheck"), "drive-harddisk", "partitionmanager")

    def build(self):
        self.t = table(["Device", "File system", "Size", "Mounted on", "Label"], 0)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(button("Check / repair", "tools-check-spelling", self.check),
                              button("Disk health (SMART)", "drive-harddisk", self.smart)))
        self.v.addWidget(note("<b>Mounted</b> file systems: btrfs is checked online (scrub: every block is read and "
                              "verified, damaged data repaired from a copy when there is one); ext4 gets a read-only check "
                              "- a few reported problems are normal while the system writes to it. "
                              "<b>Not mounted</b>: full check and repair. To repair the system partition itself, start the "
                              "%s live USB stick." % NAME))
        self.refresh()

    def refresh(self):
        rows = []
        try:
            data = json.loads(ro("fs-list") or out(["lsblk", "-J", "-o", "NAME,PATH,FSTYPE,SIZE,MOUNTPOINT,LABEL,TYPE"]))
        except ValueError:
            data = {}

        def walk(devs):
            for d in devs or []:
                if d.get("fstype") and d.get("fstype") not in ("swap", "crypto_LUKS", "LVM2_member", "linux_raid_member", "iso9660", "squashfs"):
                    rows.append([d.get("path", ""), d.get("fstype", ""), d.get("size", ""), d.get("mountpoint") or "", d.get("label") or ""])
                walk(d.get("children"))
        walk(data.get("blockdevices"))
        fill(self.t, rows)

    def check(self):
        dev = selected(self.t)
        if dev:
            self.act("Check %s" % dev, "fs-check", dev, quick=False)

    def smart(self):
        dev = selected(self.t)
        if not dev:
            return
        if not have("smartctl"):
            self.act("Install smartmontools", "pkg-install", "smartmontools", quick=False)
        disk = "/dev/" + (out(["lsblk", "-no", "PKNAME", dev]).splitlines() or [""])[0] if out(["lsblk", "-no", "PKNAME", dev]) else dev
        QMessageBox.information(self, "Disk health", out(["smartctl", "-H", "-A", disk], 60)[-3000:] or "no SMART data")


# ============================================================ System: memory & swap
class SchedExtModule(Module):
    title, desc = "CPU scheduler (sched-ext)", "BPF CPU schedulers of the CachyOS kernel (LAVD, bpfland, rusty ...) with CachyOS's sched-ext manager"
    icons = (cci("scheduler"), "cpu", "preferences-system-performance")

    def build(self):
        self.state = QLabel()
        self.state.setWordWrap(True)
        self.v.addWidget(self.state)
        self.v.addLayout(hbox(button("Open the sched-ext manager", "preferences-system-performance", self.open_mgr)))
        self.v.addWidget(note(
            "<b>sched-ext</b> lets the CachyOS kernel run a CPU scheduler written as a BPF program, switched while the "
            "system runs - no reboot. <i>scx_lavd</i> and <i>scx_bpfland</i> favour interactive use and gaming, "
            "<i>scx_rusty</i> spreads load on many-core CPUs; <i>none</i> is the kernel's own scheduler (BORE on CachyOS). "
            "The manager (<tt>scx-manager</tt>, by CachyOS) starts and stops a scheduler, sets its mode and makes it "
            "start at boot (<tt>scx_loader</tt>)."))
        self.v.addStretch(1)
        self.refresh()

    def refresh(self):
        st = read_file("/sys/kernel/sched_ext/state").strip()
        ops = read_file("/sys/kernel/sched_ext/root/ops").strip()
        if not st:
            txt = "This kernel has no sched-ext support - the CachyOS kernels have it."
        elif st == "enabled" and ops:
            txt = "Running scheduler: <b>%s</b>" % ops
        else:
            txt = "No sched-ext scheduler running - the kernel's own scheduler is active (%s)." % st
        for u in ("scx_loader.service", "scx.service"):
            if unit_exists(u):
                txt += " &nbsp; %s: %s, %s" % (u, out(["systemctl", "is-active", u]).strip() or "inactive",
                                              "starts at boot" if out(["systemctl", "is-enabled", u]).strip().startswith("enabled")
                                              else "not started at boot")
                break
        if not have("scx-manager"):
            txt += "<br><i>scx-manager is not installed.</i>"
        self.state.setText(txt)

    def open_mgr(self):
        if launch(["scx-manager"], ["cachyos-kernel-manager"]):
            return
        if QMessageBox.question(self, "sched-ext manager", "scx-manager (and the sched-ext schedulers) are not installed. "
                                "Install them now?") == QMessageBox.StandardButton.Yes:
            self.act("Install scx-manager", "pkg-install", "scx-manager", "scx-scheds", quick=False)
            launch(["scx-manager"])


class MemoryModule(Module):
    title, desc = "Memory & swap", "Swappiness, zram (compressed swap in RAM), swap file: on / off, usage, size"
    icons = (cci("memory"), "memory", "media-flash")

    def build(self):
        self.info = QLabel(); self.v.addWidget(self.info)
        self.swaps = table(["Swap", "Type", "Size", "Used", "Priority"], 0); self.swaps.setMaximumHeight(130)
        self.v.addWidget(self.swaps)
        g = QGroupBox("Swappiness"); gl = QHBoxLayout(g)
        self.swp = QSpinBox(); self.swp.setRange(0, 200)
        gl.addWidget(QLabel("vm.swappiness:")); gl.addWidget(self.swp)
        gl.addWidget(button("Apply", "dialog-ok-apply", lambda: self.act("Swappiness", "swappiness", self.swp.value())))
        gl.addWidget(QLabel("<small>lower = keep programs in RAM longer (10-60 for desktops, 100-180 with zram)</small>")); gl.addStretch(1)
        self.v.addWidget(g)
        g = QGroupBox("zram - compressed swap in RAM (fast, no disk writes)"); gl = QHBoxLayout(g)
        self.zstate = QLabel(); gl.addWidget(self.zstate)
        self.zsize = QSpinBox(); self.zsize.setRange(5, 200); self.zsize.setSuffix(" % of RAM"); self.zsize.setValue(50)
        self.zalg = QComboBox(); self.zalg.addItems(["zstd", "lz4", "lzo-rle", "lzo"])
        gl.addWidget(self.zsize); gl.addWidget(self.zalg)
        gl.addWidget(button("On / apply", "media-playback-start", lambda: self.act(
            "zram", "zram", "on", self.zsize.value(), self.zalg.currentText(), quick=False)))
        gl.addWidget(button("Off", "media-playback-stop", lambda: self.act("zram off", "zram", "off"))); gl.addStretch(1)
        self.v.addWidget(g)
        g = QGroupBox("Swap file (on disk; needed for hibernation)"); gl = QHBoxLayout(g)
        self.fstate = QLabel(); gl.addWidget(self.fstate)
        self.fsize = QSpinBox(); self.fsize.setRange(256, 262144); self.fsize.setSingleStep(1024); self.fsize.setSuffix(" MiB")
        gl.addWidget(self.fsize)
        gl.addWidget(button("Create / resize", "list-add", lambda: self.act(
            "Swap file", "swapfile", "create", self.fsize.value(), quick=False)))
        gl.addWidget(button("Remove", "edit-delete", lambda: self.act("Swap file", "swapfile", "remove", quick=False))); gl.addStretch(1)
        self.v.addWidget(g)
        g = QGroupBox("systemd-oomd - ends the biggest memory user before the system freezes"); gl = QHBoxLayout(g)
        self.ostate = QLabel(); gl.addWidget(self.ostate)
        gl.addWidget(button("On", "media-playback-start", lambda: self.act("systemd-oomd on", "oomd", "on")))
        gl.addWidget(button("Off", "media-playback-stop", lambda: self.act("systemd-oomd off", "oomd", "off")))
        gl.addWidget(QLabel("<small>CachyOS settings: acts on swap use, leaves your desktop session alone</small>")); gl.addStretch(1)
        self.v.addWidget(g)
        self.v.addWidget(note("On btrfs the swap file lives in its own subvolume <tt>/swap</tt>, so snapshots keep working."))
        self.v.addStretch(1)
        self.refresh()

    def refresh(self):
        mem = dict((l.split(":")[0], int(l.split()[1])) for l in read_file("/proc/meminfo").splitlines() if l.split()[1:2] and l.split()[1].isdigit())
        tot, av = mem.get("MemTotal", 0), mem.get("MemAvailable", 0)
        st, sf = mem.get("SwapTotal", 0), mem.get("SwapFree", 0)
        self.info.setText("RAM: <b>%.1f GiB</b>, in use %.1f GiB &nbsp;&nbsp; Swap: <b>%.1f GiB</b>, in use %.1f GiB" % (
            tot / 1048576, (tot - av) / 1048576, st / 1048576, (st - sf) / 1048576))
        rows, z, f = [], False, None
        for l in read_file("/proc/swaps").splitlines()[1:]:
            s = l.split()
            if len(s) >= 5:
                rows.append([s[0], s[1], "%.1f GiB" % (int(s[2]) / 1048576), "%.1f GiB" % (int(s[3]) / 1048576), s[4]])
                z = z or "zram" in s[0]
                if s[1] == "file":
                    f = s[0]
        fill(self.swaps, rows)
        self.swp.setValue(int(read_file("/proc/sys/vm/swappiness").strip() or 60))
        zc = read_file("/etc/systemd/zram-generator.conf") if os.path.exists("/etc/systemd/zram-generator.conf") \
            else read_file("/usr/lib/systemd/zram-generator.conf")
        boot = "[zram0]" in zc
        self.zstate.setText("<b>%s</b>%s" % ("on" if z else "off", " (at boot)" if boot else ""))
        m = re.search(r"zram-size\s*=\s*ram\s*\*\s*(\d+)\s*/\s*100", zc)
        if m:
            self.zsize.setValue(int(m.group(1)))
        self.fstate.setText("<b>%s</b>" % (f or "none"))
        oa = out(["systemctl", "is-active", "systemd-oomd.service"]).strip()
        oe = out(["systemctl", "is-enabled", "systemd-oomd.service"]).strip()
        self.ostate.setText("<b>%s</b>%s" % ("on" if oa == "active" else "off", " (at boot)" if oe == "enabled" else ""))
        self.fsize.setValue(max(256, min(262144, (os.path.getsize(f) // 1048576) if f and os.path.exists(f) else tot // 1024)))


# ============================================================ System: USB security
class USBModule(Module):
    title, desc = "USB security", "USBGuard: only allowed USB devices work (keyboards and mice always do); block USB sticks and disks"
    icons = (cci("usb"), "drive-removable-media-usb", "media-removable")

    def build(self):
        svc = "usbguard"
        self.svc = service_box(self, svc, "USBGuard (protects against BadUSB devices)")
        self.v.addWidget(self.svc)
        self.v.addLayout(hbox(
            button("Turn on (allow keyboards, mice and the devices connected now)", "media-playback-start",
                   lambda: self.act("USBGuard on", "usbguard-setup", "on", quick=False)),
            button("Turn off and allow all USB devices", "media-playback-stop",
                   lambda: self.act("USBGuard off", "usbguard-setup", "off", quick=False)),
            button("Re-authorize all USB devices now", "view-refresh",
                   lambda: self.act("Re-authorize USB devices", "usbguard-reauthorize", quick=False))))
        self.t = table(["#", "Status", "ID", "Device"], 3)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(button("Allow", "dialog-ok", lambda: self.dev("usbguard-allow")),
                              button("Block", "dialog-cancel", lambda: self.dev("usbguard-block"))))
        g = QGroupBox("USB storage"); gl = QHBoxLayout(g)
        self.stor = QLabel(); gl.addWidget(self.stor); gl.addStretch(1)
        gl.addWidget(button("Block USB sticks and disks", "object-locked", lambda: self.act("USB storage", "usb-storage", "block")))
        gl.addWidget(button("Allow", "object-unlocked", lambda: self.act("USB storage", "usb-storage", "allow")))
        self.v.addWidget(g)
        self.v.addWidget(note("With USBGuard on, new USB devices are blocked until you allow them here - except pure input "
                              "devices (every interface HID class <tt>03</tt>: keyboards, mice), which work on any port. "
                              "A keyboard that also has other functions (storage, audio) must be allowed here. Turning USBGuard "
                              "off re-authorizes every blocked device at once."))
        self.refresh()

    def refresh(self):
        self.svc.update_state()
        rows = []
        for l in ro("usbguard-list").splitlines():
            m = re.match(r'^(\d+): (\S+) id (\S+).*?name "([^"]*)"', l)
            if m:
                rows.append([m.group(1), m.group(2), m.group(3), m.group(4)])
        fill(self.t, rows)
        self.stor.setText("USB storage: <b>%s</b>" % ("blocked" if os.path.exists("/etc/modprobe.d/50-%s-usb-storage.conf" % ID) else "allowed"))

    def dev(self, cmd):
        n = selected(self.t)
        if n:
            self.act(cmd, cmd, n)


# ============================================================ System: hardening
HARDENING = [
    ("kernel.kptr_restrict", 2, "Hide kernel addresses from users (makes exploits harder)"),
    ("kernel.dmesg_restrict", 1, "Only administrators can read the kernel log"),
    ("kernel.unprivileged_bpf_disabled", 1, "No BPF programs for normal users"),
    ("net.core.bpf_jit_harden", 2, "Harden the BPF compiler"),
    ("kernel.yama.ptrace_scope", 1, "Programs can only debug their own child processes"),
    ("kernel.kexec_load_disabled", 1, "No loading of another kernel at runtime (kexec)"),
    ("kernel.sysrq", 176, "Magic SysRq keys: only sync, remount read-only and reboot"),
    ("kernel.perf_event_paranoid", 3, "Performance counters only for administrators"),
    ("dev.tty.ldisc_autoload", 0, "No automatic loading of terminal line disciplines"),
    ("fs.protected_symlinks", 1, "Protected symbolic links in shared folders (/tmp)"),
    ("fs.protected_hardlinks", 1, "Protected hard links"),
    ("fs.protected_fifos", 2, "Protected named pipes in shared folders"),
    ("fs.protected_regular", 2, "Protected files in shared folders"),
    ("fs.suid_dumpable", 0, "No core dumps of programs that run with extra rights"),
    ("net.ipv4.tcp_syncookies", 1, "Protection against SYN flood attacks"),
    ("net.ipv4.conf.all.rp_filter", 1, "Drop packets with forged source addresses"),
    ("net.ipv4.conf.default.rp_filter", 1, "... also for new network interfaces"),
    ("net.ipv4.conf.all.accept_redirects", 0, "Ignore ICMP redirects (IPv4)"),
    ("net.ipv4.conf.default.accept_redirects", 0, "... also for new interfaces"),
    ("net.ipv6.conf.all.accept_redirects", 0, "Ignore ICMP redirects (IPv6)"),
    ("net.ipv6.conf.default.accept_redirects", 0, "... also for new interfaces"),
    ("net.ipv4.conf.all.send_redirects", 0, "Do not send ICMP redirects (this is not a router)"),
    ("net.ipv4.conf.all.accept_source_route", 0, "Drop source-routed packets (IPv4)"),
    ("net.ipv6.conf.all.accept_source_route", 0, "Drop source-routed packets (IPv6)"),
    ("net.ipv4.icmp_echo_ignore_broadcasts", 1, "Ignore broadcast pings"),
    ("net.ipv4.conf.all.log_martians", 1, "Log packets with impossible addresses"),
]


class HardeningModule(Module):
    title, desc = "System hardening", "Kernel and network security settings (sysctl), unused protocols, core dumps"
    icons = (cci("hardening"), "security-high", "preferences-security")

    def build(self):
        self.t = table(["Setting", "Recommended", "Now", "What it does"], 3)
        self.v.addWidget(self.t)
        self.v.addLayout(hbox(button("Select all", "edit-select-all", lambda: self.check_all(True)),
                              button("Select none", "edit-select-none", lambda: self.check_all(False)),
                              None,
                              button("Apply selected", "dialog-ok-apply", self.apply),
                              button("Remove all", "edit-undo", lambda: self.act("Hardening", "harden-reset")), stretch_end=False))
        g = QGroupBox("More"); gl = QVBoxLayout(g)
        self.mods = QLabel(); self.core = QLabel()
        gl.addLayout(hbox(self.mods, None,
                          button("Block", "object-locked", lambda: self.act("Protocols", "harden-modules", "on")),
                          button("Allow", "object-unlocked", lambda: self.act("Protocols", "harden-modules", "off")), stretch_end=False))
        gl.addLayout(hbox(self.core, None,
                          button("Off", "object-locked", lambda: self.act("Core dumps", "coredumps", "off")),
                          button("On", "object-unlocked", lambda: self.act("Core dumps", "coredumps", "on")), stretch_end=False))
        self.v.addWidget(g)
        self.v.addWidget(note("Ticked settings are saved in <tt>/etc/sysctl.d/90-%s-hardening.conf</tt> and applied now and at "
                              "every boot. Firewall, AppArmor and USB security have their own pages." % ID))
        self.refresh()

    def refresh(self):
        saved = read_file("/etc/sysctl.d/90-%s-hardening.conf" % ID)
        rows = []
        for k, val, dsc in HARDENING:
            it = QTableWidgetItem(k)
            it.setFlags(it.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            it.setCheckState(Qt.CheckState.Checked if (re.search(r"^%s\s*=" % re.escape(k), saved, re.M) or not saved)
                             else Qt.CheckState.Unchecked)
            now = read_file("/proc/sys/" + k.replace(".", "/")).strip() or "-"
            rows.append([it, str(val), now, dsc])
        fill(self.t, rows)
        self.mods.setText("Rarely used network protocols and old file systems (DCCP, SCTP, RDS, TIPC, cramfs, HFS ...): <b>%s</b>" % (
            "blocked" if os.path.exists("/etc/modprobe.d/90-%s-hardening.conf" % ID) else "allowed"))
        self.core.setText("Core dumps (memory images of crashed programs): <b>%s</b>" % (
            "off" if os.path.exists("/etc/security/limits.d/90-%s-nocore.conf" % ID) else "on"))

    def check_all(self, on):
        for r in range(self.t.rowCount()):
            self.t.item(r, 0).setCheckState(Qt.CheckState.Checked if on else Qt.CheckState.Unchecked)

    def apply(self):
        kv = ["%s=%s" % (self.t.item(r, 0).text(), self.t.item(r, 1).text()) for r in range(self.t.rowCount())
              if self.t.item(r, 0).checkState() == Qt.CheckState.Checked]
        if kv:
            self.act("Hardening", "harden-apply", *kv, quick=False)
        else:
            self.act("Hardening", "harden-reset")


# ============================================================ Info
class InfoModule(Module):
    """a page of text (rich HTML)"""
    html = ""

    def build(self):
        self.tb = QTextBrowser()
        self.tb.setOpenExternalLinks(False)
        self.tb.anchorClicked.connect(lambda u: open_url(u.toString()))
        self.v.addWidget(self.tb)
        self.refresh()

    def refresh(self):
        self.tb.setHtml(self.content())

    def content(self):
        return self.html


class AboutModule(InfoModule):
    title, desc = "About this OS", "%s: versions, repositories, kernel, init system, hardware" % NAME
    icons = (cci("about"), "help-about", "hwinfo")

    def content(self):
        osr = dict(re.findall(r'^([A-Z_]+)="?(.*?)"?$', read_file("/etc/os-release"), re.M))
        repos = [r for r in re.findall(r"^\[([^\]]+)\]", read_file("/etc/pacman.conf"), re.M) if r != "options"]
        npk = len(out(["pacman", "-Qq"]).splitlines())
        nfp = len(out(["flatpak", "list", "--app", "--columns=application"]).splitlines()) if have("flatpak") else 0
        cpu = (re.search(r"model name\s*:\s*(.*)", read_file("/proc/cpuinfo")) or [None, "?"])[1]
        mt = re.search(r"MemTotal:\s+(\d+)", read_file("/proc/meminfo"))
        up = float((read_file("/proc/uptime").split() or ["0"])[0])
        inst = out(["stat", "-c", "%w", "/"]).split(".")[0]
        rows = [("System", osr.get("PRETTY_NAME", NAME)), ("Based on", "CachyOS (Arch Linux)"),
                ("Version", osr.get("VERSION_ID") or osr.get("BUILD_ID") or "rolling release"),
                ("Init system", "systemd %s" % (out(["systemctl", "--version"]).split() + ["", ""])[1]),
                ("Kernel", os.uname().release), ("Desktop", os.environ.get("CC_UENV_XDG_CURRENT_DESKTOP") or os.environ.get("XDG_CURRENT_DESKTOP", "-")),
                ("Repositories", ", ".join(repos)), ("Packages", "%d (pacman) + %d Flatpak apps" % (npk, nfp)),
                ("Processor", cpu), ("Memory", "%.1f GiB" % (int(mt.group(1)) / 1048576 if mt else 0)),
                ("Graphics", "; ".join(g for g, _ in gpus()) or "-"), ("Installed", inst if inst and inst != "-" else "-"),
                ("Running for", "%d h %d min" % (up // 3600, up % 3600 // 60)), ("Website", '<a href="%s">%s</a>' % (URL, URL))]
        return ("<h2>%s</h2><p>A fast, good-looking desktop system: CachyOS with KDE Plasma and <b>systemd</b>, the "
                "<b>CachyOS kernel</b> (BORE scheduler), x86-64-v3 / v4 optimised packages when the processor supports them, "
                "the CachyOS, Arch and <b>Chaotic-AUR</b> repositories, the AUR (paru, yay) and Flathub.</p>"
                "<table cellpadding='4'>%s</table>" % (NAME, "".join("<tr><td><b>%s</b></td><td>%s</td></tr>" % r for r in rows)))


class SystemdModule(InfoModule):
    title, desc = "systemd", "How systemd runs services, logs, timers and sessions on %s" % NAME
    icons = (cci("init"), "help-contents")
    html = """
<h2>systemd on %s</h2>
<p>The <b>init system</b> is the first program the kernel starts (PID 1). %s uses <b>systemd</b>: services start in
parallel, each in its own control group, logs go to the journal, and timers and sockets can start services on demand.</p>
<table border='1' cellspacing='0' cellpadding='5'>
<tr><th>Part</th><th>Tool / path</th><th>What it does</th></tr>
<tr><td><b>Service manager</b></td><td><tt>systemctl start | stop | enable | status</tt></td><td>starts, supervises and restarts services (Services module)</td></tr>
<tr><td><b>Unit files</b></td><td><tt>/usr/lib/systemd/system</tt>, own ones in <tt>/etc/systemd/system</tt></td><td>describe services, sockets, timers and mounts</td></tr>
<tr><td><b>Journal</b></td><td><tt>journalctl -b -p err</tt></td><td>kernel and service logs of every boot (Boot &amp; service check)</td></tr>
<tr><td><b>Sessions</b></td><td><tt>loginctl</tt> / systemd-logind</td><td>logins, seats, power button and lid</td></tr>
<tr><td><b>Timers</b></td><td><tt>systemctl list-timers</tt></td><td>scheduled jobs (snapshots, cache cleaning, fstrim)</td></tr>
<tr><td><b>User services</b></td><td><tt>systemctl --user</tt></td><td>per-user background services (PipeWire, portals)</td></tr>
<tr><td><b>zram</b></td><td><tt>/etc/systemd/zram-generator.conf</tt></td><td>compressed swap in RAM (Memory &amp; swap)</td></tr>
</table>""" % (NAME, NAME)


# ============================================================ Welcome
class WelcomePage(QWidget):
    def __init__(self, win):
        super().__init__()
        outer = QVBoxLayout(self)
        sc = QScrollArea(); sc.setWidgetResizable(True); sc.setFrameShape(QFrame.Shape.NoFrame)
        outer.addWidget(sc)
        w = QWidget(); sc.setWidget(w)
        v = QVBoxLayout(w)
        head = QHBoxLayout()
        logo = QLabel()
        for p in ("/usr/share/pixmaps/%s.svg" % ID, "/usr/share/pixmaps/%s.png" % ID):
            if os.path.exists(p):
                logo.setPixmap(QIcon(p).pixmap(128, 128))
                break
        head.addWidget(logo)
        osr = dict(re.findall(r'^([A-Z_]+)="?(.*?)"?$', read_file("/etc/os-release"), re.M))
        t = QLabel("<span style='font-size:22pt;font-weight:700'>Welcome to %s</span><br>"
                   "<span style='font-size:11pt'>%s</span>" % (NAME, osr.get("PRETTY_NAME", NAME)))
        head.addWidget(t, 1)
        v.addLayout(head)
        v.addWidget(note(
            "<p><b>%s</b> is a fast, good-looking desktop system built on <b>CachyOS</b> - Arch Linux "
            "optimised for speed - with KDE Plasma and systemd.</p>"
            "<p>It brings the <b>CachyOS kernel</b> (BORE scheduler, optimised for speed and gaming), the newest "
            "packages from the CachyOS, Arch and Chaotic-AUR repositories, the whole AUR through "
            "<b>paru</b> and <b>yay</b>, Flatpak apps from Flathub, and its own look: the Layan and Tela themes, "
            "%s wallpapers, boot splash and GRUB theme.</p>"
            "<p>Security: the <b>firewall</b> (firewalld) and <b>AppArmor</b> are installed but <b>off</b> by default - "
            "turn them on below (or in Services); no internet connection is needed. Remote access (SSH, RDP, VNC) and file sharing (Samba) stay off until you turn them on.</p>"
            "<p>This Control Center brings the system settings together: services, users and groups, drivers, "
            "kernels, the boot menu, snapshots and backups, memory and swap, USB security, hardening, printing, the "
            "hardware overview, updates, software, mirrors and the pacman keyring. "
            "Opened from the menu it runs with administrator rights (the password is asked once). At login it "
            "shows this page without asking - <b>Run as administrator</b> (bottom left) unlocks everything.</p>" % (NAME, NAME)))
        info = QGroupBox("This computer")
        f = QFormLayout(info)
        f.addRow("System", QLabel(osr.get("PRETTY_NAME", NAME)))
        f.addRow("Kernel", QLabel(os.uname().release))
        f.addRow("Init system", QLabel("systemd"))
        f.addRow("Desktop", QLabel(os.environ.get("XDG_CURRENT_DESKTOP", "-")))
        f.addRow("Processor", QLabel((re.search(r"model name\s*:\s*(.*)", read_file("/proc/cpuinfo")) or [None, "?"])[1]))
        mt = re.search(r"MemTotal:\s+(\d+)", read_file("/proc/meminfo"))
        f.addRow("Memory", QLabel("%.1f GiB" % (int(mt.group(1)) / 1048576 if mt else 0)))
        v.addWidget(info)
        if not LIVE:
            sec = QGroupBox("Security (off by default)")
            sl = QFormLayout(sec)
            self.fw_state, self.aa_state = QLabel(), QLabel()
            sl.addRow("Firewall (firewalld):", hbox(
                self.fw_state,
                button("Turn on", "security-high", lambda: self.sec_act("Firewall on", "firewall-setup", "on")),
                button("Turn off", "security-low", lambda: self.sec_act("Firewall off", "firewall-setup", "off"))))
            sl.addRow("AppArmor:", hbox(
                self.aa_state,
                button("Turn on", "security-high", lambda: self.sec_act("AppArmor on", "apparmor-setup", "on")),
                button("Turn off", "security-low", lambda: self.sec_act("AppArmor off", "apparmor-setup", "off"))))
            sl.addRow(note("The firewall blocks incoming connections except the ones you allow (KDE Connect is allowed; "
                           "SSH, RDP, VNC and Samba open their ports when you turn them on). AppArmor confines programs "
                           "that have a profile; it becomes active after a reboot."))
            v.addWidget(sec)
            self.sec_refresh()
        acts = QHBoxLayout()
        if LIVE and have("%s-installer" % ID):
            acts.addWidget(button("Install %s" % NAME, ID, lambda: as_user(["%s-installer" % ID])))
        acts.addWidget(button("Update the system", "system-software-update",
                              lambda: open_terminal(["/usr/bin/%s-update" % ID]) if have("%s-update" % ID)
                              else open_terminal(["sh", "-c", "paru -Syu || yay -Syu || sudo pacman -Syu; read -rp 'Enter to close ' _"])))
        acts.addWidget(button("Software (Package Installer)", "system-software-install",
                              lambda: launch(["cachyos-pi"], ["cachyos-packageinstaller"], ["bazaar"])))
        acts.addWidget(button("Website", "internet-web-browser", lambda: open_url(URL)))
        acts.addWidget(button("CachyOS wiki", "help-contents", lambda: open_url("https://wiki.cachyos.org/")))
        acts.addWidget(button("Arch wiki", "help-contents", lambda: open_url("https://wiki.archlinux.org/")))
        acts.addStretch(1)
        v.addLayout(acts)
        self.auto = QCheckBox("Show the %s Control Center when I log in" % NAME)
        self.auto.setChecked(not os.path.exists(self.flag()))
        self.auto.toggled.connect(self.set_auto)
        v.addWidget(self.auto)
        v.addStretch(1)

    def sec_act(self, title, *args):
        run(self, title, *args, quick=False)
        self.sec_refresh()

    def sec_refresh(self):
        def st(unit):
            return out(["systemctl", "is-active", unit]).strip(), out(["systemctl", "is-enabled", unit]).strip()
        a, e = st("firewalld.service")
        if not have("firewall-cmd"):
            fw = "not installed (Turn on installs it)"
        else:
            fw = "<b>on</b>" if a == "active" else "off" + (" (starts at the next boot)" if e == "enabled" else "")
        self.fw_state.setText(fw)
        loaded = read_file("/sys/module/apparmor/parameters/enabled").strip() == "Y" and \
            "apparmor" in read_file("/sys/kernel/security/lsm")
        a, e = st("apparmor.service")
        if not have("apparmor_parser"):
            aa = "not installed (Turn on installs it)"
        elif loaded and a == "active":
            aa = "<b>on</b>"
        elif e == "enabled":
            aa = "on after the next reboot"
        else:
            aa = "off"
        self.aa_state.setText(aa)

    @staticmethod
    def flag():
        return os.path.join(UHOME, ".config", "%s-control-center-no-autostart" % ID)

    def set_auto(self, on):
        if on:
            sh_user(["rm", "-f", self.flag()])
        else:
            sh_user(["sh", "-c", 'mkdir -p "$HOME/.config" && touch "$1"', "sh", self.flag()])


# ============================================================ main window
CATEGORIES = [
    ("Services", (cci("cat-services"), "preferences-system-services"),
     [ServicesModule, FirewallModule, AppArmorModule, RemoteModule, SambaModule, DNSModule]),
    ("Users & groups", (cci("cat-users"), "system-users"), [UsersModule, GroupsModule, DesktopConfigModule]),
    ("System", (cci("cat-system"), "preferences-system"),
     [DriversModule, KernelsModule, BootModule, ShellModule, SnapshotsModule, BootCheckModule, FsCheckModule,
      SchedExtModule, MemoryModule, USBModule, HardeningModule, PrintingModule, HardwareModule]),
    ("Install & update", (cci("cat-install"), "system-software-install"),
     [UpdatesModule, SoftwareModule, GamingModule, MirrorsModule, KeyringModule, FlatpakModule]),
    ("Info", (cci("cat-info"), "help-about"), [AboutModule, SystemdModule]),
]
ALL = ("All modules", (cci("cat-all"), "view-grid"))
PAGES = ["welcome", "services", "users", "system", "install", "info"]     # + "all": the switch on


class Category(QWidget):
    """YaST-style page: a grid of module tiles; a module opens in place (Back returns)"""

    def __init__(self, win, title, ico, modules, sections=None):
        """sections: [(title, icon names, modules)] - the "All modules" page (headings, smaller tiles)"""
        super().__init__()
        self.win = win
        self.stack = QStackedWidget()
        v = QVBoxLayout(self)
        v.setContentsMargins(0, 0, 0, 0)
        v.addWidget(self.stack)
        self.scroll = scroll = QScrollArea(); scroll.setWidgetResizable(True); scroll.setFrameShape(QFrame.Shape.NoFrame)
        grid_page = QWidget()
        scroll.setWidget(grid_page)
        gv = QVBoxLayout(grid_page)
        head = QHBoxLayout()
        hi = QLabel()
        hi.setPixmap(icon(*ico).pixmap(48, 48))
        head.addWidget(hi)
        head.addWidget(QLabel("<span style='font-size:18pt;font-weight:600'>%s</span>" % title), 1)
        gv.addLayout(head)
        self.tiles, self.heads = [], []
        compact = sections is not None
        cols = 4 if compact else 3
        for stitle, sico, mods in (sections or [(None, None, modules)]):
            if stitle:
                h = QLabel("<span style='font-size:13pt;font-weight:600'>%s</span>" % stitle)
                hl = QHBoxLayout(); hi2 = QLabel(); hi2.setPixmap(icon(*sico).pixmap(24, 24))
                hl.addWidget(hi2); hl.addWidget(h, 1)
                hw = QWidget(); hw.setLayout(hl); gv.addWidget(hw)
            grid = QGridLayout()
            mine = []
            for i, m in enumerate(mods):
                b = QPushButton()          # YaST-like tile: big icon, title, wrapped description
                b.setFlat(True)
                b.setCursor(Qt.CursorShape.PointingHandCursor)
                b.setToolTip(m.desc)
                b.setMinimumSize(200 if compact else 240, 140 if compact else 170)
                b.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
                tl = QVBoxLayout(b)
                ic = QLabel(); ic.setPixmap(icon(*m.icons).pixmap(48 if compact else 64, 48 if compact else 64))
                tt = QLabel("<b>%s</b>" % m.title)
                ds = QLabel(m.desc); ds.setWordWrap(True)
                for lab in (ic, tt, ds):
                    lab.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
                    lab.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
                    tl.addWidget(lab)
                tt.setStyleSheet("font-size: %dpt" % (11 if compact else 12))
                tl.addStretch(1)
                b.clicked.connect(lambda _=False, mm=m: self.open(mm))
                grid.addWidget(b, i // cols, i % cols)
                self.tiles.append((b, m)); mine.append(b)
            for c in range(cols):
                grid.setColumnStretch(c, 1)
            gv.addLayout(grid)
            if stitle:
                self.heads.append((hw, mine))
        gv.addStretch(1)
        self.stack.addWidget(scroll)
        self.loaded = {}

    def scroll_to(self, i):
        """all-modules page: show section i (category i) at the top"""
        self.stack.setCurrentIndex(0)
        if 0 <= i < len(self.heads):
            hw = self.heads[i][0]
            QApplication.processEvents()
            self.scroll.verticalScrollBar().setValue(hw.y())

    def open(self, m):
        if m not in self.loaded:
            QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
            try:
                page = QWidget()
                v = QVBoxLayout(page)
                back = button("Back", "go-previous", lambda: self.stack.setCurrentIndex(0))
                v.addLayout(hbox(back))
                v.addWidget(m(self.win), 1)
                self.stack.addWidget(page)
                self.loaded[m] = page
            finally:
                QApplication.restoreOverrideCursor()
        self.stack.setCurrentWidget(self.loaded[m])

    def filter(self, text):
        text = text.lower()
        n = 0
        for b, m in self.tiles:
            ok = not text or text in (m.title + " " + m.desc).lower()
            b.setVisible(ok)
            n += ok
        for hw, mine in self.heads:            # headings of empty sections disappear
            hw.setVisible(any(not b.isHidden() for b in mine))
        return n


class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("%s Control Center%s" % (NAME, " - administrator (%s)" % USER if ROOT else ""))
        self.proc = None
        self.setWindowIcon(icon("%s/%s-control-center.svg" % (ICONS, ID), "/usr/share/pixmaps/%s.svg" % ID, "preferences-system"))
        self.resize(1180, 760)
        split = QSplitter()
        side = QWidget()
        sv = QVBoxLayout(side)
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search ...")
        self.search.setClearButtonEnabled(True)
        self.search.textChanged.connect(self.do_search)
        sv.addWidget(self.search)
        # switch: every module of every category on one page (not a category of its own)
        self.allbtn = QCheckBox("Show all modules")
        self.allbtn.setIcon(icon(*ALL[1]))
        self.allbtn.setToolTip("On: all modules on one page, grouped by category - a category in the list jumps to its section")
        self.allbtn.toggled.connect(self.show_all)
        sv.addWidget(self.allbtn)
        self.nav = QListWidget()
        self.nav.setIconSize(QSize(36, 36))
        self.nav.setSpacing(3)
        self.nav.setMaximumWidth(250)
        sv.addWidget(self.nav)
        if not ROOT:      # started at login without a password: one click gives the full window
            adm = button("Run as administrator", "dialog-password", self.elevate,
                         "Asks for the password once; then no change needs it again")
            sv.addWidget(adm)
        self.pages = QStackedWidget()
        self.cats = []
        self.nav.addItem(QListWidgetItem(icon(cci("cat-welcome"), "go-home"), "Welcome"))
        self.pages.addWidget(WelcomePage(self))
        for title, ico, mods in CATEGORIES:
            self.nav.addItem(QListWidgetItem(icon(*ico), title))
            c = Category(self, title, ico, mods)
            self.cats.append(c)
            self.pages.addWidget(c)
        self.allpage = Category(self, ALL[0], ALL[1], [], sections=CATEGORIES)     # shown by the switch
        self.pages.addWidget(self.allpage)
        self.nav.currentRowChanged.connect(self.nav_changed)
        self.nav.setCurrentRow(0)
        split.addWidget(side)
        split.addWidget(self.pages)
        split.setStretchFactor(1, 1)
        self.setCentralWidget(split)

    def show_all(self, on):
        if on:
            self.pages.setCurrentWidget(self.allpage)
            row = self.nav.currentRow()
            if row >= 1:
                self.allpage.scroll_to(row - 1)
        else:
            self.allpage.filter("")
            self.pages.setCurrentIndex(max(self.nav.currentRow(), 0))

    def nav_changed(self, row):
        if self.allbtn.isChecked():
            if row == 0:                    # Welcome: leave the all-modules view
                self.allbtn.setChecked(False)
            else:
                self.allpage.scroll_to(row - 1)
                return
        self.pages.setCurrentIndex(max(row, 0))

    def elevate(self):
        row = self.nav.currentRow()
        page = "all" if self.allbtn.isChecked() else (PAGES[row] if 0 <= row < len(PAGES) else "welcome")
        env = QProcessEnvironment.systemEnvironment()
        for k in ("CC_NO_ROOT", "CC_AUTOSTART"):
            env.remove(k)
        env.insert("CC_RELAUNCH", "1")
        self.proc = QProcess(self)
        self.proc.setProcessEnvironment(env)
        self.proc.finished.connect(self.elevated)
        self.proc.errorOccurred.connect(lambda _e: self.show())
        self.hide()
        self.proc.start("/usr/bin/%s-control-center" % ID, [page])

    def elevated(self, rc, _status):
        if rc in (126, 127):          # no password given: back to this window
            self.show()
        else:
            QApplication.quit()

    def do_search(self, text):
        for c in self.cats + [self.allpage]:
            c.stack.setCurrentIndex(0)
            c.filter(text)
        if text and not self.allbtn.isChecked():
            self.allbtn.setChecked(True)       # matches of every category on one page
        if text:
            self.allpage.scroll.verticalScrollBar().setValue(0)


def kde_icon_theme():
    """outside Plasma Qt may not know the icon theme: use the one from kdeglobals"""
    if QIcon.themeName() not in ("", "hicolor") and QIcon.hasThemeIcon("system-users"):
        return
    names = []
    cfg = os.environ.get("XDG_CONFIG_HOME") or os.path.join(UHOME, ".config")
    for f in (os.path.join(cfg, "kdeglobals"), os.path.join(UHOME, ".config", "kdeglobals"), "/etc/xdg/kdeglobals"):
        m = re.search(r"^\[Icons\][^\[]*?^Theme=(\S+)", read_file(f), re.M | re.S)
        if m:
            names.append(m.group(1))
    for n in names + ["Tela-dark", "Tela", "breeze-dark", "breeze", "Papirus-Dark", "Adwaita"]:
        if os.path.isdir("/usr/share/icons/" + n):
            QIcon.setThemeName(n)
            return


def main():
    app = QApplication(sys.argv)
    kde_icon_theme()
    app.setApplicationName("%s Control Center" % NAME)
    app.setDesktopFileName("%s-control-center" % ID)
    if len(sys.argv) > 1 and sys.argv[1] in ("--help", "-h"):
        print("%s-control-center [%s|all]   (runs as root: asks for the administrator password)" % (ID, "|".join(PAGES)))
        return 0
    w = Main()
    if len(sys.argv) > 1 and sys.argv[1] in PAGES:
        w.nav.setCurrentRow(PAGES.index(sys.argv[1]))
    elif len(sys.argv) > 1 and sys.argv[1] == "all":
        w.allbtn.setChecked(True)
    w.show()
    rc = app.exec()
    os._exit(rc)      # don't wait for update checks / searches that are still running


if __name__ == "__main__":
    sys.exit(main())
