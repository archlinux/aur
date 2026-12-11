#!/usr/bin/env python3
"""larpcity-config — configuration menu for LarpCity (AUR: larpcity-bin).

Separate from the launch icon: this edits Proton selection, MangoHud, graphics
settings and writes the Steam library entry, but never starts the game.

The interface follows the system locale (LC_ALL / LC_MESSAGES / LANG): Chinese
for zh_*, English otherwise. Override with LARPCITY_LANG=zh|en.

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

from PyQt6.QtWidgets import (
    QApplication, QCheckBox, QComboBox, QFormLayout, QGroupBox, QHBoxLayout,
    QLabel, QMessageBox, QPushButton, QTabWidget, QVBoxLayout, QWidget,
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
MANGOHUD_CONF = CFG_DIR / "MangoHud.conf"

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


# ---------------------------------------------------------------- i18n
def saved_lang() -> str:
    """Language stored by the menu itself: '' (follow the system), 'zh' or 'en'."""
    if LAUNCHER_CONF.exists():
        for line in LAUNCHER_CONF.read_text(errors="ignore").splitlines():
            m = re.match(r'^\s*LARPCITY_LANG\s*=\s*"?([a-z]*)"?\s*$', line)
            if m:
                return m.group(1)
    return ""


def detect_lang() -> str:
    forced = os.environ.get("LARPCITY_LANG", "").lower() or saved_lang()
    if forced in ("zh", "en"):
        return forced
    for var in ("LC_ALL", "LC_MESSAGES", "LANGUAGE", "LANG"):
        v = os.environ.get(var, "").lower()
        if v.startswith(("zh", "chinese")):
            return "zh"
    return "en"


LANG = detect_lang()

STR = {
    "zh": {
        "title": "LarpCity 设置",
        "tab_run": "运行", "tab_hud": "HUD", "tab_gfx": "画质",
        "tab_steam": "Steam", "tab_tools": "工具",
        "apply": "应用",
        "language": "语言：", "lang_system": "跟随系统", "lang_restart": "切换语言会重启设置窗口。",
        "proton": "Proton 版本：", "auto": "自动检测 / 不指定",
        "console": "主机预设：", "resolution": "输出分辨率：", "framerate": "帧率上限：",
        "run_note": "series-s：8–12 GB 显存（1080p 级）；series-x：16 GB+。\n"
                    "改 Proton 或分辨率需要重启游戏。",
        "hud_enable": "启动时显示 MangoHud 性能层",
        "hud_group": "HUD 预设", "hud_preset": "预设：",
        "hud_hint": "fps：帧率 + 帧时间曲线\n"
                    "full：再加 CPU/GPU 占用、温度、功耗、显存、分辨率\n"
                    "游戏内 Shift_R + F12 可随时开关",
        "hud_edit": "编辑 MangoHud.conf…",
        "upscaler": "上采样：", "upscale_mode": "上采样模式：", "fg": "帧生成：",
        "tex": "纹理质量：", "bvh": "光追 BVH：", "refl": "反射质量：", "shadow": "阴影质量：",
        "gfx_warn": "10 GB 显存下：帧生成（2x）会因显存不足严重掉帧，建议 off。\n"
                    "画质档位对帧率影响很小，瓶颈在 CPU 侧。",
        "steam_intro": "把 LarpCity 添加为 Steam 库中的“本地应用”。\n"
                       "需要先完全退出 Steam；会先备份 shortcuts.vdf。",
        "steam_add": "添加到 Steam 库", "steam_remove": "从 Steam 库移除",
        "steam_found": "找到 userdata：", "none": "无",
        "steam_running": "Steam 正在运行，请先完全退出 Steam 再操作。",
        "no_userdata": "找不到 Steam userdata 目录（Steam 装好了吗？）。",
        "added": "已写入", "exists": "已存在，跳过", "removed": "已移除",
        "no_entry": "没有找到 LarpCity 条目。",
        "tool_data": "打开游戏数据目录", "tool_config": "打开配置目录",
        "tool_play": "打开 play.log", "tool_crash": "打开 crashes.log",
        "tool_install": "打开安装目录", "tool_zip": "导出诊断包（zip-logs）",
        "exporting": "正在导出，请稍候…", "no_exe": "找不到 larp.exe",
        "done": "完成", "saved": "已保存。Proton 与分辨率改动会在下次启动生效。",
        "vdf_unsupported": "shortcuts.vdf 里含有本工具不认识的字段类型，已放弃写入以免损坏。",
    },
    "en": {
        "title": "LarpCity Settings",
        "tab_run": "Runtime", "tab_hud": "HUD", "tab_gfx": "Graphics",
        "tab_steam": "Steam", "tab_tools": "Tools",
        "apply": "Apply",
        "language": "Language:", "lang_system": "Follow system", "lang_restart": "Switching restarts this window.",
        "proton": "Proton version:", "auto": "Auto-detect",
        "console": "Console profile:", "resolution": "Output resolution:", "framerate": "Frame-rate cap:",
        "run_note": "series-s: 8-12 GB VRAM (1080p class); series-x: 16 GB+.\n"
                    "Proton and resolution changes need a game restart.",
        "hud_enable": "Show MangoHud at launch",
        "hud_group": "HUD preset", "hud_preset": "Preset:",
        "hud_hint": "fps: frame rate + frame-time graph\n"
                    "full: plus CPU/GPU usage, temperatures, power, VRAM, resolution\n"
                    "Toggle in game with Shift_R + F12",
        "hud_edit": "Edit MangoHud.conf…",
        "upscaler": "Upscaler:", "upscale_mode": "Upscaler mode:", "fg": "Frame generation:",
        "tex": "Texture quality:", "bvh": "Ray-tracing BVH:", "refl": "Reflections:", "shadow": "Shadows:",
        "gfx_warn": "On 10 GB VRAM, frame generation 2x collapses for lack of memory; keep it off.\n"
                    "Quality tiers barely change the frame rate: the CPU side is the limit.",
        "steam_intro": "Add LarpCity to your Steam library as a non-Steam game.\n"
                       "Quit Steam completely first; shortcuts.vdf is backed up.",
        "steam_add": "Add to Steam library", "steam_remove": "Remove from Steam library",
        "steam_found": "Found userdata: ", "none": "none",
        "steam_running": "Steam is running. Quit it completely and try again.",
        "no_userdata": "No Steam userdata directory found (is Steam installed?).",
        "added": "written", "exists": "already present, skipped", "removed": "removed",
        "no_entry": "No LarpCity entry found.",
        "tool_data": "Open game data directory", "tool_config": "Open config directory",
        "tool_play": "Open play.log", "tool_crash": "Open crashes.log",
        "tool_install": "Open install directory", "tool_zip": "Export diagnostics (zip-logs)",
        "exporting": "Exporting, please wait…", "no_exe": "larp.exe not found",
        "done": "done", "saved": "Saved. Proton and resolution changes apply on the next launch.",
        "vdf_unsupported": "shortcuts.vdf contains a field type this tool does not know; nothing was written.",
    },
}


def tr(key: str) -> str:
    return STR[LANG].get(key, STR["en"].get(key, key))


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
    lines = path.read_text(errors="ignore").splitlines() if path.exists() else []
    pending = dict(updates)
    for i, line in enumerate(lines):
        m = re.match(r"^\s*#?\s*([A-Za-z0-9_]+)\s*=", line)
        if m and m.group(1) in pending:
            key = m.group(1)
            val = pending.pop(key)
            lines[i] = f'{key}="{val}"' if val is not None else f"# {key}="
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
            label = name + (f"  ({ver})" if ver else "")
            found[str(real)] = (label, str(real))
    return sorted(found.values())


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
            v = int(val)
            if v > 0x7FFFFFFF:
                v -= 0x100000000
            out += struct.pack("<i", v)
        elif t == 0x07:
            out += struct.pack("<Q", int(val))
    return bytes(out)


def steam_entry_appid() -> int:
    import zlib
    return (zlib.crc32((EXE + "LarpCity").encode()) | 0x80000000) & 0xFFFFFFFF


def _entry_appid(entry) -> int:
    """appid of one shortcut entry, as an unsigned 32-bit value."""
    for t, k, v in entry:
        if k == "appid":
            return int(v) & 0xFFFFFFFF
    return 0


def _shortcuts_node(items) -> list | None:
    for t, n, v in items:
        if t == 0x00 and n == "shortcuts" and isinstance(v, list):
            return v
    return None


def steam_shortcut() -> list:
    return [
        (0x02, "appid", steam_entry_appid()),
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


def _steam_running() -> bool:
    return subprocess.run(["pgrep", "-x", "steam"], capture_output=True).returncode == 0


def add_steam_shortcut() -> str:
    users = steam_userdata()
    if not users:
        return tr("no_userdata")
    if _steam_running():
        return tr("steam_running")
    appid = steam_entry_appid()
    done = []
    for ud in users:
        vdf = ud / "config" / "shortcuts.vdf"
        vdf.parent.mkdir(parents=True, exist_ok=True)
        try:
            items = parse_vdf(vdf.read_bytes())[0] if vdf.exists() else []
        except (ValueError, IndexError):
            return tr("vdf_unsupported")
        node = _shortcuts_node(items)
        if node is None:
            node = []
            items.append((0x00, "shortcuts", node))
        if any(_entry_appid(v) == appid for t, _, v in node if t == 0x00 and isinstance(v, list)):
            done.append(f"{ud.name}: {tr('exists')}")
            continue
        idx = max([int(n) for t, n, _ in node if t == 0x00 and str(n).isdigit()] + [-1]) + 1
        node.append((0x00, str(idx), steam_shortcut()))
        if vdf.exists():
            shutil.copy2(vdf, vdf.with_suffix(".vdf.bak"))
        vdf.write_bytes(dump_vdf(items))
        done.append(f"{ud.name}: {tr('added')}")
    return "\n".join(done)


def remove_steam_shortcut() -> str:
    users = steam_userdata()
    if not users:
        return tr("no_userdata")
    if _steam_running():
        return tr("steam_running")
    appid = steam_entry_appid()
    done = []
    for ud in users:
        vdf = ud / "config" / "shortcuts.vdf"
        if not vdf.exists():
            continue
        try:
            items = parse_vdf(vdf.read_bytes())[0]
        except (ValueError, IndexError):
            return tr("vdf_unsupported")
        node = _shortcuts_node(items)
        if node is None:
            continue
        kept = [(t, n, v) for t, n, v in node
                if not (t == 0x00 and isinstance(v, list) and _entry_appid(v) == appid)]
        if len(kept) == len(node):
            continue
        for i, (t, n, v) in enumerate(items):
            if t == 0x00 and n == "shortcuts":
                items[i] = (t, n, [(0x00, str(j), v2) for j, (_, _, v2) in enumerate(kept)])
                break
        shutil.copy2(vdf, vdf.with_suffix(".vdf.bak"))
        vdf.write_bytes(dump_vdf(items))
        done.append(f"{ud.name}: {tr('removed')}")
    return "\n".join(done) or tr("no_entry")


# ---------------------------------------------------------------- UI
class Window(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle(tr("title"))
        self.resize(760, 640)
        tabs = QTabWidget()
        tabs.addTab(self.tab_run(), tr("tab_run"))
        tabs.addTab(self.tab_hud(), tr("tab_hud"))
        tabs.addTab(self.tab_gfx(), tr("tab_gfx"))
        tabs.addTab(self.tab_steam(), tr("tab_steam"))
        tabs.addTab(self.tab_tools(), tr("tab_tools"))
        lay = QVBoxLayout(self)
        top = QHBoxLayout()
        top.addWidget(QLabel(tr("language")))
        self.lang_box = QComboBox()
        self.lang_box.addItem(tr("lang_system"), "")
        self.lang_box.addItem("中文", "zh")
        self.lang_box.addItem("English", "en")
        cur_lang = saved_lang()
        idx = self.lang_box.findData(cur_lang)
        self.lang_box.setCurrentIndex(idx if idx >= 0 else 0)
        self.lang_box.currentIndexChanged.connect(self.change_lang)
        top.addWidget(self.lang_box)
        top.addStretch(1)
        lay.addLayout(top)
        lay.addWidget(tabs)
        self.status = QLabel("")
        self.status.setWordWrap(True)
        bar = QHBoxLayout()
        apply_btn = QPushButton(tr("apply"))
        apply_btn.clicked.connect(self.apply_all)
        bar.addWidget(self.status, 1)
        bar.addWidget(apply_btn)
        lay.addLayout(bar)
        self.reload()

    def tab_run(self) -> QWidget:
        w = QWidget()
        f = QFormLayout(w)
        self.proton = QComboBox()
        self.proton.addItem(tr("auto"), "")
        for label, path in proton_versions():
            self.proton.addItem(label, path)
        f.addRow(tr("proton"), self.proton)
        self.console = QComboBox()
        self.console.addItems(["series-s", "series-x"])
        f.addRow(tr("console"), self.console)
        self.resolution = QComboBox()
        self.resolution.addItems(RESOLUTIONS)
        f.addRow(tr("resolution"), self.resolution)
        self.framerate = QComboBox()
        self.framerate.addItems(FRAME_RATES)
        f.addRow(tr("framerate"), self.framerate)
        note = QLabel(tr("run_note"))
        note.setWordWrap(True)
        f.addRow(note)
        return w

    def tab_hud(self) -> QWidget:
        w = QWidget()
        v = QVBoxLayout(w)
        self.hud_enable = QCheckBox(tr("hud_enable"))
        v.addWidget(self.hud_enable)
        box = QGroupBox(tr("hud_group"))
        f = QFormLayout(box)
        self.hud_preset = QComboBox()
        self.hud_preset.addItems(["off", "fps", "full"])
        f.addRow(tr("hud_preset"), self.hud_preset)
        hint = QLabel(tr("hud_hint"))
        hint.setWordWrap(True)
        f.addRow(hint)
        v.addWidget(box)
        btn = QPushButton(tr("hud_edit"))
        btn.clicked.connect(lambda: self.open_path(MANGOHUD_CONF))
        v.addWidget(btn)
        v.addStretch(1)
        return w

    def tab_gfx(self) -> QWidget:
        w = QWidget()
        f = QFormLayout(w)
        self.upscaler = QComboBox()
        self.upscaler.addItems(UPSCALERS)
        f.addRow(tr("upscaler"), self.upscaler)
        self.upscale_mode = QComboBox()
        self.upscale_mode.addItems(UPSCALE_MODES)
        f.addRow(tr("upscale_mode"), self.upscale_mode)
        self.fg = QComboBox()
        self.fg.addItems(FG)
        f.addRow(tr("fg"), self.fg)
        self.tex = QComboBox()
        self.tex.addItems(QUALITY)
        f.addRow(tr("tex"), self.tex)
        self.bvh = QComboBox()
        self.bvh.addItems(QUALITY)
        f.addRow(tr("bvh"), self.bvh)
        self.refl = QComboBox()
        self.refl.addItems(QUALITY)
        f.addRow(tr("refl"), self.refl)
        self.shadow = QComboBox()
        self.shadow.addItems(QUALITY)
        f.addRow(tr("shadow"), self.shadow)
        warn = QLabel(tr("gfx_warn"))
        warn.setWordWrap(True)
        f.addRow(warn)
        return w

    def tab_steam(self) -> QWidget:
        w = QWidget()
        v = QVBoxLayout(w)
        lbl = QLabel(tr("steam_intro"))
        lbl.setWordWrap(True)
        v.addWidget(lbl)
        b1 = QPushButton(tr("steam_add"))
        b1.clicked.connect(lambda: self.safe(add_steam_shortcut))
        b2 = QPushButton(tr("steam_remove"))
        b2.clicked.connect(lambda: self.safe(remove_steam_shortcut))
        v.addWidget(b1)
        v.addWidget(b2)
        users = steam_userdata()
        info = QLabel(tr("steam_found") + (", ".join(u.name for u in users) or tr("none")))
        info.setWordWrap(True)
        v.addWidget(info)
        v.addStretch(1)
        return w

    def tab_tools(self) -> QWidget:
        w = QWidget()
        v = QVBoxLayout(w)
        for text, target in [
            (tr("tool_data"), HOME / ".local/share/larp"),
            (tr("tool_config"), CFG_DIR),
            (tr("tool_play"), PLAY_LOG),
            (tr("tool_crash"), DATA_DIR / "7952987A" / "crashes.log"),
            (tr("tool_install"), LIBDIR),
        ]:
            b = QPushButton(text)
            b.clicked.connect(lambda _=False, t=target: self.open_path(t))
            v.addWidget(b)
        b = QPushButton(tr("tool_zip"))
        b.clicked.connect(self.zip_logs)
        v.addWidget(b)
        v.addStretch(1)
        return w

    def change_lang(self, _index: int) -> None:
        value = self.lang_box.currentData()
        self.apply_all()
        write_kv(LAUNCHER_CONF, {"LARPCITY_LANG": value or None})
        env = dict(os.environ)
        if value:
            env["LARPCITY_LANG"] = value
        else:
            env.pop("LARPCITY_LANG", None)
        os.execve(sys.executable, [sys.executable, os.path.abspath(__file__)], env)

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
            return self.report(tr("no_exe"))
        self.report(tr("exporting"))
        QApplication.processEvents()
        r = subprocess.run([str(exe), "zip-logs"], cwd=str(LIBDIR),
                           capture_output=True, text=True)
        self.report((r.stdout or r.stderr).strip()[-600:] or tr("done"))

    def safe(self, fn) -> None:
        try:
            self.report(fn())
        except Exception as exc:  # noqa: BLE001 - a slot must never raise
            self.report(f"{type(exc).__name__}: {exc}")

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
        CFG_DIR.mkdir(parents=True, exist_ok=True)
        MANGOHUD_CONF.write_text(HUD_PRESETS.get(self.hud_preset.currentText(), HUD_PRESETS["full"]))
        self.status.setText(tr("saved"))


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("larpcity-config")
    win = Window()
    win.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
