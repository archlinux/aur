#!/usr/bin/env python3
"""larpcity-config — configuration menu for LarpCity (AUR: larpcity-bin).

Separate from the launch icon: this edits Proton selection, MangoHud, graphics
settings and writes the Steam library entry, but never starts the game.

Writes to:
  ~/.config/larp/larpcity.conf   (launcher options: HUD, console profile)
  ~/.config/larp/linux.env       (PROTONPATH and LARP_* environment)
  ~/.local/share/larp/data/7952987A/settings.ini  (graphics)
  Steam userdata/<id>/config/shortcuts.vdf        (library entry)
"""
from __future__ import annotations

import os
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication, QCheckBox, QComboBox, QFormLayout, QGroupBox, QHBoxLayout,
    QLabel, QLineEdit, QMessageBox, QPushButton, QTabWidget, QVBoxLayout, QWidget,
)

HOME = Path.home()
CFG_DIR = Path(os.environ.get("XDG_CONFIG_HOME", HOME / ".config")) / "larp"
LAUNCHER_CONF = CFG_DIR / "larpcity.conf"
LINUX_ENV = CFG_DIR / "linux.env"
DATA_DIR = Path(os.environ.get("LARP_LINUX_DATA", HOME / ".local/share/larp")) / "data"
SETTINGS = DATA_DIR / "7952987A" / "settings.ini"
PLAY_LOG = HOME / ".local/share/larp/play.log"
LIBDIR = Path(os.environ.get("LARPCITY_LIBDIR", "/opt/larpcity"))
ICON = "/usr/share/icons/hicolor/256x256/apps/larpcity.png"
EXE = "/usr/bin/larpcity"

PROTON_ROOTS = [
    HOME / ".local/share/Steam/compatibilitytools.d",
    HOME / ".steam/steam/compatibilitytools.d",
    HOME / ".steam/steam/steamapps/common",
    HOME / ".local/share/Steam/steamapps/common",
    Path("/usr/share/steam/compatibilitytools.d"),
]

RESOLUTIONS = ["default", "3840x2160", "3440x1440", "2560x1440", "1920x1080", "1664x936", "1280x720"]
FRAME_RATES = ["default", "30", "40", "60", "120", "240"]
UPSCALERS = ["default", "dlss", "fsr", "off"]
UPSCALE_MODES = ["default", "native", "ultra quality", "quality", "balanced", "performance", "ultra performance"]
QUALITY = ["default", "low", "medium", "high", "ultra"]
FG = ["default", "off", "2x", "3x", "4x", "5x", "6x"]
HUD_PRESETS = {
    "off": "",
    "fps": "fps\nframe_timing\n",
    "full": ("fps\nframe_timing\ncpu_stats\ncpu_temp\ngpu_stats\ngpu_temp\ngpu_name\n"
             "gpu_power\nvram\nram\nresolution\nengine\nposition=top-left\nfont_size=18\n"
             "background_alpha=0.35\n"),
}
MANGOHUD_CONF = CFG_DIR / "MangoHud.conf"


# ---------------------------------------------------------------- config I/O
def read_kv(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    if path.exists():
        for line in path.read_text(errors="ignore").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, _, v = line.partition("=")
            val = v.strip().strip('"')
            out[k.strip()] = os.path.expanduser(os.path.expandvars(val))
    return out


def write_kv(path: Path, updates: dict[str, str | None]) -> None:
    """Replace or append keys, keeping comments and order."""
    lines = path.read_text(errors="ignore").splitlines() if path.exists() else []
    pending = dict(updates)
    for i, line in enumerate(lines):
        m = re.match(r"^\s*#?\s*([A-Za-z0-9_]+)\s*=", line)
        if m and m.group(1) in pending:
            key = m.group(1)
            val = pending.pop(key)
            if val is None:
                lines[i] = f"# {line.lstrip('# ')}"
            else:
                lines[i] = f'{key}="{val}"'
    for key, val in pending.items():
        if val is not None:
            lines.append(f'{key}="{val}"')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")


def read_ini(path: Path) -> dict[str, str]:
    out: dict[str, str] = {}
    if path.exists():
        for line in path.read_text(errors="ignore").splitlines():
            m = re.match(r"^([a-z0-9_]+)\s*=\s*(.+?)\s*$", line)
            if m and not line.lstrip().startswith(";"):
                out[m.group(1)] = m.group(2)
    return out


def write_ini(path: Path, updates: dict[str, str]) -> None:
    lines = path.read_text(errors="ignore").splitlines() if path.exists() else []
    pending = dict(updates)
    for i, line in enumerate(lines):
        m = re.match(r"^([a-z0-9_]+)\s*=", line)
        if m and m.group(1) in pending:
            lines[i] = f"{m.group(1)} = {pending.pop(m.group(1))}"
    for k, v in pending.items():
        lines.append(f"{k} = {v}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")


# ---------------------------------------------------------------- proton scan
def proton_versions() -> list[tuple[str, str]]:
    """Every Proton under the usual roots, de-duplicated by real path."""
    found: dict[str, tuple[str, str]] = {}
    for root in PROTON_ROOTS:
        if not root.is_dir():
            continue
        for d in sorted(root.iterdir()):
            try:
                real = d.resolve()
            except OSError:
                continue
            if not real.is_dir() or not (real / "proton").exists():
                continue
            name = real.name
            if name.endswith("Runtime") or "AntiCheat" in name:
                continue
            if str(real) in found:
                continue
            ver = ""
            vf = real / "version"
            if vf.exists():
                parts = vf.read_text(errors="ignore").split()
                ver = parts[-1] if parts else ""
            label = f"{name}" + (f"  ({ver})" if ver else "")
            found[str(real)] = (label, str(real))
    return sorted(found.values())


def current_proton() -> str:
    env = read_kv(LINUX_ENV)
    return env.get("PROTONPATH", "")


# ---------------------------------------------------------------- steam VDF
def steam_userdata() -> list[Path]:
    roots = [HOME / ".local/share/Steam", HOME / ".steam/steam", HOME / ".steam/root"]
    out: list[Path] = []
    for r in roots:
        ud = r / "userdata"
        if ud.is_dir():
            out += [p for p in ud.iterdir() if p.is_dir() and (p / "config").is_dir()]
    return out


def parse_vdf(buf: bytes, i: int = 0):
    """Minimal binary VDF reader -> (object, next_index)."""
    result: list[tuple[int, str, object]] = []
    while i < len(buf):
        t = buf[i]
        if t == 0x08:
            return result, i + 1
        i += 1
        end = buf.index(b"\x00", i)
        name = buf[i:end].decode("utf-8", "replace")
        i = end + 1
        if t == 0x00:
            obj, i = parse_vdf(buf, i)
            result.append((t, name, obj))
        elif t == 0x01:
            end = buf.index(b"\x00", i)
            result.append((t, name, buf[i:end].decode("utf-8", "replace")))
            i = end + 1
        elif t == 0x02:
            result.append((t, name, struct.unpack("<i", buf[i:i + 4])[0]))
            i += 4
        elif t == 0x07:
            result.append((t, name, struct.unpack("<Q", buf[i:i + 8])[0]))
            i += 8
        else:
            raise ValueError(f"unsupported VDF type 0x{t:02x} in '{name}'")
    return result, i


def dump_vdf(items) -> bytes:
    out = bytearray()
    for t, name, val in items:
        out.append(t)
        out += name.encode() + b"\x00"
        if t == 0x00:
            out += dump_vdf(val)
            out.append(0x08)
        elif t == 0x01:
            out += str(val).encode() + b"\x00"
        elif t == 0x02:
            out += struct.pack("<i", int(val))
        elif t == 0x07:
            out += struct.pack("<Q", int(val))
    return bytes(out)


def crc32_appid(exe: str, name: str) -> int:
    import zlib
    return (zlib.crc32((exe + name).encode()) | 0x80000000) & 0xFFFFFFFF


def steam_entry_appid() -> int:
    return crc32_appid(EXE, "LarpCity")


def add_steam_shortcut() -> str:
    users = steam_userdata()
    if not users:
        return "找不到 Steam userdata 目录（Steam 装好了吗？）"
    if _steam_running():
        return "Steam 正在运行，请先完全退出 Steam 再导入。"
    appid = steam_entry_appid()
    entry = [
        (0x02, "appid", appid),
        (0x01, "AppName", "LarpCity"),
        (0x01, "Exe", f'"{EXE}"'),
        (0x01, "StartDir", f'"{LIBDIR}"'),
        (0x01, "icon", ICON),
        (0x01, "ShortcutPath", ""),
        (0x01, "LaunchOptions", ""),
        (0x02, "IsHidden", 0),
        (0x02, "AllowDesktopConfig", 1),
        (0x02, "AllowOverlay", 1),
        (0x02, "OpenVR", 0),
        (0x02, "Devkit", 0),
        (0x01, "DevkitGameID", ""),
        (0x02, "DevkitOverrideAppID", 0),
        (0x02, "LastPlayTime", 0),
        (0x01, "FlatpakAppID", ""),
        (0x00, "tags", []),
    ]
    done = []
    for ud in users:
        vdf = ud / "config" / "shortcuts.vdf"
        vdf.parent.mkdir(parents=True, exist_ok=True)
        if vdf.exists():
            shutil.copy2(vdf, vdf.with_suffix(".vdf.bak"))
            items, _ = parse_vdf(vdf.read_bytes())
            idx = 0
            found = False
            for t, name, val in items:
                if t == 0x00 and isinstance(val, list):
                    for _, k, v in val:
                        if k == "appid" and v == appid:
                            found = True
                    idx = max(idx, int(name) + 1)
            if found:
                done.append(f"{ud.name}: 已存在，跳过")
                continue
            items = [(0x00, str(idx), entry)] + items
        else:
            items = [(0x00, "0", entry)]
        vdf.write_bytes(dump_vdf(items))
        done.append(f"{ud.name}: 已写入 {vdf}")
    return "\n".join(done)


def remove_steam_shortcut() -> str:
    users = steam_userdata()
    if not users:
        return "找不到 Steam userdata 目录。"
    if _steam_running():
        return "Steam 正在运行，请先完全退出 Steam。"
    appid = steam_entry_appid()
    done = []
    for ud in users:
        vdf = ud / "config" / "shortcuts.vdf"
        if not vdf.exists():
            continue
        items, _ = parse_vdf(vdf.read_bytes())
        kept = []
        removed = False
        for t, name, val in items:
            if t == 0x00 and isinstance(val, list):
                ids = [v for _, k, v in val if k == "appid"]
                if ids and ids[0] == appid:
                    removed = True
                    continue
            kept.append((t, name, val))
        if removed:
            shutil.copy2(vdf, vdf.with_suffix(".vdf.bak"))
            vdf.write_bytes(dump_vdf([(0x00, str(i), v) for i, (_, _, v) in enumerate(kept)]))
            done.append(f"{ud.name}: 已移除")
    return "\n".join(done) or "没有找到 LarpCity 条目。"


def _steam_running() -> bool:
    return subprocess.run(["pgrep", "-x", "steam"], capture_output=True).returncode == 0


# ---------------------------------------------------------------- UI
class Window(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("LarpCity 设置 / Settings")
        self.resize(720, 620)
        tabs = QTabWidget()
        tabs.addTab(self.tab_run(), "运行 / Runtime")
        tabs.addTab(self.tab_hud(), "HUD / 性能层")
        tabs.addTab(self.tab_gfx(), "画质 / Graphics")
        tabs.addTab(self.tab_steam(), "Steam / 库")
        tabs.addTab(self.tab_tools(), "工具 / Tools")
        lay = QVBoxLayout(self)
        lay.addWidget(tabs)
        self.status = QLabel("")
        self.status.setWordWrap(True)
        bar = QHBoxLayout()
        apply_btn = QPushButton("应用 / Apply")
        apply_btn.clicked.connect(self.apply_all)
        bar.addWidget(self.status, 1)
        bar.addWidget(apply_btn)
        lay.addLayout(bar)
        self.reload()

    # -- tabs
    def tab_run(self) -> QWidget:
        w = QWidget()
        f = QFormLayout(w)
        self.proton = QComboBox()
        self.proton.addItem("自动检测 / Auto-detect", "")
        for label, path in proton_versions():
            self.proton.addItem(label, path)
        f.addRow("Proton 版本 / version:", self.proton)
        self.console = QComboBox()
        self.console.addItems(["series-s", "series-x"])
        f.addRow("主机预设 / Console profile:", self.console)
        self.resolution = QComboBox()
        self.resolution.addItems(RESOLUTIONS)
        f.addRow("输出分辨率 / Resolution:", self.resolution)
        self.framerate = QComboBox()
        self.framerate.addItems(FRAME_RATES)
        f.addRow("帧率上限 / Frame-rate cap:", self.framerate)
        note = QLabel(
            "series-s：8–12 GB VRAM / 1080p-class；series-x：16 GB+\n"
            "改 Proton 或分辨率需要重启游戏 / Proton and resolution changes need a restart")
        note.setWordWrap(True)
        f.addRow(note)
        return w

    def tab_hud(self) -> QWidget:
        w = QWidget()
        v = QVBoxLayout(w)
        self.hud_enable = QCheckBox("启动时显示 MangoHud / Show MangoHud at launch")
        v.addWidget(self.hud_enable)
        box = QGroupBox("HUD 预设 / HUD preset")
        f = QFormLayout(box)
        self.hud_preset = QComboBox()
        self.hud_preset.addItems(["off", "fps", "full"])
        f.addRow("预设 / Preset:", self.hud_preset)
        hint = QLabel(
            "fps：帧率 + 帧时间 / FPS + frame time\n"
            "full：+ CPU/GPU 占用、温度、功耗、显存 / usage, temp, power, VRAM\n"
            "游戏内 Shift_R + F12 开关 / toggle in game")
        hint.setWordWrap(True)
        f.addRow(hint)
        v.addWidget(box)
        btn = QPushButton("编辑 MangoHud.conf… / Edit")
        btn.clicked.connect(lambda: self.open_path(MANGOHUD_CONF))
        v.addWidget(btn)
        v.addStretch(1)
        return w

    def tab_gfx(self) -> QWidget:
        w = QWidget()
        f = QFormLayout(w)
        self.upscaler = QComboBox()
        self.upscaler.addItems(UPSCALERS)
        f.addRow("上采样 / Upscaler:", self.upscaler)
        self.upscale_mode = QComboBox()
        self.upscale_mode.addItems(UPSCALE_MODES)
        f.addRow("上采样模式 / Upscaler mode:", self.upscale_mode)
        self.fg = QComboBox()
        self.fg.addItems(FG)
        f.addRow("帧生成 / Frame generation:", self.fg)
        self.tex = QComboBox()
        self.tex.addItems(QUALITY)
        f.addRow("纹理质量 / Texture quality:", self.tex)
        self.bvh = QComboBox()
        self.bvh.addItems(QUALITY)
        f.addRow("光追 BVH / Ray-tracing BVH:", self.bvh)
        self.refl = QComboBox()
        self.refl.addItems(QUALITY)
        f.addRow("反射质量 / Reflections:", self.refl)
        self.shadow = QComboBox()
        self.shadow.addItems(QUALITY)
        f.addRow("阴影质量 / Shadows:", self.shadow)
        warn = QLabel(
            "10 GB VRAM：帧生成 2x 会因显存不足严重掉帧 / frame generation 2x collapses on a full card\n"
            "画质档位影响很小，瓶颈在 CPU / quality tiers barely matter, the CPU side is the limit")
        warn.setWordWrap(True)
        f.addRow(warn)
        return w

    def tab_steam(self) -> QWidget:
        w = QWidget()
        v = QVBoxLayout(w)
        lbl = QLabel(
            "把 LarpCity 添加为 Steam 库中的“本地应用” / Add LarpCity to your Steam library as a non-Steam game\n"
            "需要先完全退出 Steam；会先备份 shortcuts.vdf / quit Steam first, shortcuts.vdf is backed up")
        lbl.setWordWrap(True)
        v.addWidget(lbl)
        b1 = QPushButton("添加到 Steam 库 / Add to Steam")
        b1.clicked.connect(lambda: self.report(add_steam_shortcut()))
        b2 = QPushButton("从 Steam 库移除 / Remove from Steam")
        b2.clicked.connect(lambda: self.report(remove_steam_shortcut()))
        v.addWidget(b1)
        v.addWidget(b2)
        users = steam_userdata()
        info = QLabel("找到 userdata / Found: " + (", ".join(u.name for u in users) or "无 / none"))
        info.setWordWrap(True)
        v.addWidget(info)
        v.addStretch(1)
        return w

    def tab_tools(self) -> QWidget:
        w = QWidget()
        v = QVBoxLayout(w)
        for text, target in [
            ("打开游戏数据目录 / Open data dir", HOME / ".local/share/larp"),
            ("打开配置目录 / Open config dir", CFG_DIR),
            ("打开 play.log / Open play.log", PLAY_LOG),
            ("打开 crashes.log / Open crashes.log", DATA_DIR / "7952987A" / "crashes.log"),
            ("打开安装目录 / Open install dir", LIBDIR),
        ]:
            b = QPushButton(text)
            b.clicked.connect(lambda _=False, t=target: self.open_path(t))
            v.addWidget(b)
        b = QPushButton("导出诊断包 / Export zip-logs")
        b.clicked.connect(self.zip_logs)
        v.addWidget(b)
        v.addStretch(1)
        return w

    # -- helpers
    def open_path(self, p: Path | str) -> None:
        p = Path(p)
        if not p.exists() and p.suffix == ".conf":
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(HUD_PRESETS["full"])
        target = str(p.parent) if p.is_file() else str(p)
        subprocess.Popen(["xdg-open", target])

    def zip_logs(self) -> None:
        exe = LIBDIR / "bin" / "larp.exe"
        if not exe.exists():
            return self.report("找不到 larp.exe / larp.exe not found")
        self.report("正在导出，请稍候… / exporting…")
        QApplication.processEvents()
        r = subprocess.run([str(exe), "zip-logs"], cwd=str(LIBDIR),
                           capture_output=True, text=True)
        self.report((r.stdout or r.stderr).strip()[-600:] or "完成 / done")

    def report(self, msg: str) -> None:
        self.status.setText(msg)

    def reload(self) -> None:
        env = read_kv(LINUX_ENV)
        conf = read_kv(LAUNCHER_CONF)
        ini = read_ini(SETTINGS)

        cur = env.get("PROTONPATH", "")
        cur = os.path.realpath(cur) if cur else ""
        i = self.proton.findData(cur)
        self.proton.setCurrentIndex(i if i >= 0 else 0)
        self.console.setCurrentText(conf.get("LARPCITY_CONSOLE", "series-s"))
        self.resolution.setCurrentText(ini.get("resolution", "default"))
        self.framerate.setCurrentText(ini.get("frame_rate", "default"))
        self.hud_enable.setChecked(conf.get("MANGOHUD", "0") == "1")
        preset = conf.get("LARPCITY_HUD_PRESET", "full")
        self.hud_preset.setCurrentText(preset if preset in HUD_PRESETS else "full")
        self.upscaler.setCurrentText(ini.get("upscaler", "default"))
        self.upscale_mode.setCurrentText(ini.get("upscaler_mode", "default"))
        self.fg.setCurrentText(ini.get("frame_generation", "default"))
        self.tex.setCurrentText(ini.get("texture_quality", "default"))
        self.bvh.setCurrentText(ini.get("bvh_quality", "default"))
        self.refl.setCurrentText(ini.get("reflection_quality", "default"))
        self.shadow.setCurrentText(ini.get("directional_shadow_quality", "default"))

    def apply_all(self) -> None:
        write_kv(LINUX_ENV, {"PROTONPATH": self.proton.currentData() or None})
        write_kv(LAUNCHER_CONF, {
            "LARPCITY_CONSOLE": self.console.currentText(),
            "MANGOHUD": "1" if self.hud_enable.isChecked() else "0",
            "LARPCITY_HUD_PRESET": self.hud_preset.currentText(),
        })
        write_ini(SETTINGS, {
            "resolution": self.resolution.currentText(),
            "frame_rate": self.framerate.currentText(),
            "upscaler": self.upscaler.currentText(),
            "upscaler_mode": self.upscale_mode.currentText(),
            "frame_generation": self.fg.currentText(),
            "texture_quality": self.tex.currentText(),
            "bvh_quality": self.bvh.currentText(),
            "reflection_quality": self.refl.currentText(),
            "directional_shadow_quality": self.shadow.currentText(),
        })
        preset = self.hud_preset.currentText()
        CFG_DIR.mkdir(parents=True, exist_ok=True)
        MANGOHUD_CONF.write_text(HUD_PRESETS.get(preset, HUD_PRESETS["full"]))
        self.status.setText("已保存 / Saved. Proton 与分辨率改动下次启动生效 / Proton & resolution changes apply on next launch.")


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("larpcity-config")
    win = Window()
    win.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
