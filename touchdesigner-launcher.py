#!/usr/bin/env python3
"""TouchDesigner launcher for AUR package - handles prefix setup + .toe patching."""

import filecmp
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

PREFIX = "/opt/touchdesigner"
WINE = f"{PREFIX}/wine/bin/wine64"
WINEBOOT = f"{PREFIX}/wine/bin/wineboot"
TD_DIR = f"{PREFIX}/td"
DXVK_DIR = f"{PREFIX}/dxvk"
WINETRICKS = f"{PREFIX}/winetricks"
DATA_DIR = f"{PREFIX}/data"
FIX_FILE = f"{PREFIX}/wine_ui_fixes.tox"
BASE_DIR = os.path.expanduser("~/.local/share/touchdesigner-linux")
BACKUP_DIR = os.path.join(BASE_DIR, "backups")
WINE_PREFIX = os.path.join(BASE_DIR, "prefix")
DOSDEVICES = os.path.join(WINE_PREFIX, "dosdevices")
INIT_FLAG = os.path.join(WINE_PREFIX, ".td_initialized")
# Persisted UI-scaling choice, written by 'touchdesigner dpi'. When present it
# takes precedence over the first-launch auto-detection.
DPI_PIN = os.path.join(WINE_PREFIX, ".td_dpi")

# TouchDesigner's default mono font is "Lucida Console", which corefonts does
# not provide. See ensure_lucida_font().
LUCIDA_SRC = f"{PREFIX}/lucon.ttf"
LUCIDA_FONTS = os.path.join(WINE_PREFIX, "drive_c", "windows", "Fonts")
LUCIDA_REG = (
    "HKLM\\Software\\Microsoft\\Windows NT\\CurrentVersion\\Fonts"
)

# td-install must not see the Wine settings below
ORIG_ENV = dict(os.environ)

os.environ["WINEDLLOVERRIDES"] = "mscoree="
os.environ["WINEDEBUG"] = "fixme-all,warn-all"
os.environ["PATH"] = f"{PREFIX}/wine/bin:{os.environ.get('PATH', '')}"
os.environ["LD_LIBRARY_PATH"] = (
    f"{PREFIX}/wine/lib:{PREFIX}/wine/lib64:{os.environ.get('LD_LIBRARY_PATH', '')}"
)
os.environ["WINEPREFIX"] = WINE_PREFIX

LICENSE_DIR = f"{WINE_PREFIX}/drive_c/ProgramData/Derivative"


def backup_license():
    """Backup license files before wineboot (which may reset prefix state)."""
    if os.path.isdir(LICENSE_DIR):
        bak = f"{LICENSE_DIR}.bak"
        shutil.rmtree(bak, True)
        shutil.copytree(LICENSE_DIR, bak, symlinks=True, dirs_exist_ok=True)
        return True
    return False


def restore_license():
    """Restore license files if wineboot cleared or overwrote them."""
    bak = f"{LICENSE_DIR}.bak"
    if os.path.isdir(bak):
        shutil.rmtree(LICENSE_DIR, True)
        shutil.copytree(bak, LICENSE_DIR, symlinks=True, dirs_exist_ok=True)
        shutil.rmtree(bak, True)


def ensure_drives():
    """Ensure essential drive symlinks exist (c:, z:).

    These are skipped during prefix copy because copytree with symlinks=True
    can't safely recreate circular/device symlinks (z:/ -> /, com* -> /dev/ttyS*)
    when the destination already exists. Wine will create additional symlinks
    (d:, com*, etc.) on first wineboot.
    """
    os.makedirs(DOSDEVICES, exist_ok=True)

    z_path = os.path.join(DOSDEVICES, "z:")
    if not os.path.islink(z_path):
        if os.path.isdir(z_path):
            print(
                "  Repairing z: drive (was copied as directory instead of symlink)..."
            )
            shutil.rmtree(z_path)
        os.symlink("/", z_path)

    c_path = os.path.join(DOSDEVICES, "c:")
    if not os.path.islink(c_path):
        drive_c = os.path.join(WINE_PREFIX, "drive_c")
        if os.path.isdir(drive_c):
            os.symlink("../drive_c", c_path)
        else:
            print("Warning: drive_c not found, wineboot may fail")


def setup_prefix():
    """Copy pre-made prefix on first run, preserving symlinks.

    Wine keeps ``system.reg`` at the root of the prefix. It marks a complete
    prefix here, so it is copied last: an interrupted first run starts over,
    and a prefix in use is never overwritten with the package defaults
    (registry, UI scaling, license).
    """
    system_reg = os.path.join(WINE_PREFIX, "system.reg")
    default_prefix = f"{PREFIX}/default-prefix"
    if not os.path.isfile(system_reg) and os.path.isdir(default_prefix):
        print("TouchDesigner - Setting up...")
        os.makedirs(WINE_PREFIX, exist_ok=True)
        for item in sorted(os.listdir(default_prefix), key=lambda i: i == "system.reg"):
            if item == "dosdevices":
                continue
            src = os.path.join(default_prefix, item)
            dst = os.path.join(WINE_PREFIX, item)
            if os.path.isdir(src):
                shutil.copytree(src, dst, symlinks=True, dirs_exist_ok=True)
            else:
                shutil.copy2(src, dst)
        _write_package_stamp()
    else:
        refresh_windows_files()
    ensure_drives()


def _package_version():
    """What the installed package contains (TouchDesigner, Soda, DXVK versions)."""
    try:
        with open(f"{PREFIX}/VERSION") as f:
            return f.read().strip()
    except OSError:
        return ""


def _write_package_stamp():
    try:
        with open(os.path.join(WINE_PREFIX, ".td_package"), "w") as f:
            f.write(_package_version())
    except OSError:
        pass


def refresh_windows_files():
    """After a package update, bring the packaged C:\\windows into the prefix.

    TouchDesigner's installer puts its Visual C++ runtimes there at build time.
    Runs once per package version, and leaves the registry, the user folders
    and ProgramData (license) alone.
    """
    template = f"{PREFIX}/default-prefix/drive_c/windows"
    version = _package_version()
    if not version or not os.path.isdir(template):
        return
    try:
        with open(os.path.join(WINE_PREFIX, ".td_package")) as f:
            if f.read().strip() == version:
                return
    except OSError:
        pass
    print("TouchDesigner - Updating the Windows files...")
    try:
        shutil.copytree(
            template, os.path.join(WINE_PREFIX, "drive_c", "windows"),
            symlinks=True, dirs_exist_ok=True,
        )
    except (OSError, shutil.Error) as e:
        print(f"  Could not update every file: {e}")
        return
    _write_package_stamp()


def copy_programdata():
    """Copy ProgramData if present.

    The package's ProgramData ships default files, including a ``Derivative``
    folder with blank license files. The user's activated licenses live in
    the same folder, so ``Derivative`` is skipped here: it must never be
    overwritten by package defaults, or TouchDesigner loses its activation
    (new System Code, re-activation needed) on the next package update.
    """
    if os.path.isdir(f"{DATA_DIR}/ProgramData"):
        target = f"{WINE_PREFIX}/drive_c/ProgramData"
        os.makedirs(target, exist_ok=True)
        for item in os.listdir(f"{DATA_DIR}/ProgramData"):
            if item.lower() == "derivative":
                continue  # user license data, never overwrite
            src = os.path.join(f"{DATA_DIR}/ProgramData", item)
            dst = os.path.join(target, item)
            if os.path.isdir(src):
                shutil.copytree(src, dst, symlinks=True, dirs_exist_ok=True)
            else:
                shutil.copy2(src, dst)


def wine_run(args, timeout=120):
    """Run a Wine command and return (returncode, stdout, stderr)."""
    env = os.environ.copy()
    try:
        r = subprocess.run(args, capture_output=True, timeout=timeout, env=env)
        return r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        return -1, b"", b"TIMEOUT"


def ensure_wine_ready():
    """Initialize Wine prefix on first launch only.

    Running wineboot on every start resets certain registry settings
    (e.g. LogPixels font size). We only run it once and track
    initialization with a flag file.
    """
    if not os.path.isfile(INIT_FLAG) and os.path.isfile(WINEBOOT):
        wine_run([WINEBOOT, "-u"], timeout=30)
        open(INIT_FLAG, "w").close()


def _detect_logical_dpi() -> int | None:
    """Detect the logical display DPI from Xft.dpi or xdpyinfo.

    This already accounts for the user's display scale factor.
    Returns the DPI value (typically 96, 120, 144, etc.) or None.
    """
    # Method 1: Xft.dpi from xrdb (fast, reliable)
    try:
        result = subprocess.run(
            ["xrdb", "-query"],
            capture_output=True, text=True, timeout=5,
        )
        for line in result.stdout.split("\n"):
            if line.strip().startswith("Xft.dpi"):
                parts = line.split(":", 1)
                if len(parts) == 2:
                    val = int(parts[1].strip())
                    if 72 <= val <= 240:
                        # Round to standard values (96, 120, 144, 192)
                        if val < 108:
                            return 96
                        elif val < 132:
                            return 120
                        elif val < 168:
                            return 144
                        else:
                            return 192
    except (FileNotFoundError, ValueError, subprocess.TimeoutExpired):
        pass

    # Method 2: xdpyinfo (fallback)
    try:
        result = subprocess.run(
            ["xdpyinfo"],
            capture_output=True, text=True, timeout=5,
        )
        for line in result.stdout.split("\n"):
            if "resolution" in line:
                m = re.search(r"(\d+)x(\d+)", line)
                if m:
                    val = int(m.group(1))
                    if 72 <= val <= 240:
                        if val < 108:
                            return 96
                        elif val < 132:
                            return 120
                        elif val < 168:
                            return 144
                        else:
                            return 192
    except (FileNotFoundError, ValueError, subprocess.TimeoutExpired):
        pass

    return None


def apply_font_dpi(is_first_launch):
    """Set LogPixels DPI for readable UI fonts in TouchDesigner.

    TouchDesigner ignores the DPI reported by Wine (winecfg / winetricks
    registry tweaks have no effect), so LogPixels must be written into the
    prefix directly. That is what this does.

    Precedence:

    - ``TD_DPI`` environment variable (session override)
    - a value pinned by ``touchdesigner dpi`` (persisted, survives updates)
    - auto-detect from Xft.dpi on the first launch only

    ``is_first_launch`` comes from the caller: by the time this runs,
    ``ensure_wine_ready()`` has already created the flag file.
    """
    dpi_env = os.environ.get("TD_DPI", "").strip().lower()
    from_pin = False

    if dpi_env == "auto":
        dpi_val = _detect_logical_dpi()
        if dpi_val:
            print(f"  Detected system DPI: {dpi_val}")
        else:
            dpi_val = 96
            print("  Could not detect DPI, using LogPixels 96")
        source = "auto-detected"
    elif dpi_env:
        try:
            dpi_val = int(dpi_env)
        except ValueError:
            print(f"  TD_DPI: invalid value '{dpi_env}', ignoring")
            return
        source = "from TD_DPI"
    elif os.path.isfile(DPI_PIN):
        try:
            with open(DPI_PIN) as f:
                dpi_val = int(f.read().strip())
        except (OSError, ValueError):
            print(f"  Ignoring malformed {DPI_PIN}")
            return
        source = "pinned by touchdesigner dpi"
        from_pin = True
    elif is_first_launch:
        dpi_val = _detect_logical_dpi()
        if dpi_val:
            print(f"  Detected system DPI: {dpi_val}")
        else:
            dpi_val = 96
            print("  Using default LogPixels 96")
        source = "auto-detected"
    else:
        return

    if dpi_val < 72:
        dpi_val = 96
    if dpi_val > 240:
        dpi_val = 240

    tmp = tempfile.mkdtemp(prefix="td_dpi_")
    reg_file = os.path.join(tmp, "dpi.reg")
    with open(reg_file, "w") as f:
        f.write(
            "REGEDIT4\n\n"
            "[HKEY_CURRENT_CONFIG\\Software\\Fonts]\n"
            f'"LogPixels"=dword:{dpi_val:08x}\n'
        )
    wine_run([WINE, "regedit", f"z:{reg_file}"], timeout=10)
    shutil.rmtree(tmp, True)

    print(f"  UI scaling: LogPixels={dpi_val} ({source})")
    if is_first_launch and not dpi_env and not from_pin:
        print("  Change it with: touchdesigner dpi <96|120|144|192>")


def ensure_dxvk():
    """Install the packaged DXVK into the prefix (D3D9/10/11 over Vulkan).

    DXVK no longer ships ``setup_dxvk.sh``, so the DLLs are copied and their
    overrides registered here, like ``td-install`` does. Doing it at launch
    also fixes prefixes created by older packages. Idempotent, and an override
    the user already set is left alone.
    """
    windows = os.path.join(WINE_PREFIX, "drive_c", "windows")
    dlls = []
    for arch, dest in (("x64", "system32"), ("x32", "syswow64")):
        src_dir = os.path.join(DXVK_DIR, arch)
        dst_dir = os.path.join(windows, dest)
        if not os.path.isdir(src_dir) or not os.path.isdir(dst_dir):
            continue
        for name in sorted(os.listdir(src_dir)):
            if not name.endswith(".dll"):
                continue
            src = os.path.join(src_dir, name)
            dst = os.path.join(dst_dir, name)
            try:
                if not os.path.isfile(dst) or not filecmp.cmp(src, dst):
                    # Replace the file: Wine may have put a symlink there
                    if os.path.lexists(dst):
                        os.remove(dst)
                    shutil.copy2(src, dst)
            except OSError as e:
                print(f"  DXVK: could not install {name}: {e}")
                return
            if arch == "x64":
                dlls.append(name[: -len(".dll")])

    missing = [d for d in dlls if d not in _dll_overrides()]
    if not missing:
        return
    tmp = tempfile.mkdtemp(prefix="td_dxvk_")
    reg_file = os.path.join(tmp, "dxvk.reg")
    with open(reg_file, "w") as f:
        f.write("REGEDIT4\n\n[HKEY_CURRENT_USER\\Software\\Wine\\DllOverrides]\n")
        for dll in missing:
            f.write(f'"{dll}"="native"\n')
    rc, _, _ = wine_run([WINE, "regedit", f"z:{reg_file}"], timeout=30)
    shutil.rmtree(tmp, True)
    if rc == 0:
        print("  DXVK installed")
    else:
        print("  DXVK: could not register the DLL overrides")


def _reg_values(reg_file, key):
    """Raw ``name -> value`` pairs of one key in a Wine registry file."""
    header = "[" + key.replace("\\", "\\\\") + "]"
    values = {}
    in_section = False
    try:
        with open(reg_file, encoding="utf-8", errors="replace") as f:
            for line in f:
                if line.startswith("["):
                    in_section = line.startswith(header)
                elif in_section and line.startswith('"') and '"=' in line:
                    name, value = line[1:].rstrip("\r\n").split('"=', 1)
                    values[name] = value
    except OSError:
        pass
    return values


def _dll_overrides():
    """Names of the DLLs that have an override in the prefix registry."""
    values = _reg_values(
        os.path.join(WINE_PREFIX, "user.reg"), "Software\\Wine\\DllOverrides"
    )
    return {name.lstrip("*").lower() for name in values}


def ensure_core_fonts():
    """Register the packaged fonts the prefix does not know yet.

    Prefixes created by packages without the Microsoft core fonts get the files
    from refresh_windows_files(), but TouchDesigner only finds Verdana, its UI
    font, once it is in the registry. Existing entries are left alone.
    """
    key = LUCIDA_REG.split("\\", 1)[1]
    packaged = _reg_values(f"{PREFIX}/default-prefix/system.reg", key)
    known = _reg_values(os.path.join(WINE_PREFIX, "system.reg"), key)
    missing = {
        name: value
        for name, value in packaged.items()
        if name not in known and os.path.isfile(os.path.join(LUCIDA_FONTS, value.strip('"')))
    }
    if not missing:
        return
    tmp = tempfile.mkdtemp(prefix="td_fonts_")
    reg_file = os.path.join(tmp, "fonts.reg")
    with open(reg_file, "w") as f:
        f.write(f"REGEDIT4\n\n[HKEY_LOCAL_MACHINE\\{key}]\n")
        for name, value in missing.items():
            f.write(f'"{name}"={value}\n')
    wine_run([WINE, "regedit", f"z:{reg_file}"], timeout=30)
    shutil.rmtree(tmp, True)


def ensure_lucida_font():
    """Install the "Lucida Console" mono font into the prefix.

    TouchDesigner uses "Lucida Console" as its default mono font (parameter
    value fields, OP names, DAT tables). It is not part of corefonts, so a
    prefix without it logs "Error Loading Default Mono Font" and renders mono
    text blank. Bundled prefixes already ship it; this covers upgrades of an
    existing user prefix that predates the fix. Idempotent.
    """
    if not os.path.isfile(LUCIDA_SRC) or not os.path.isdir(LUCIDA_FONTS):
        return

    target = os.path.join(LUCIDA_FONTS, "lucon.ttf")
    if not os.path.isfile(target):
        try:
            shutil.copy2(LUCIDA_SRC, target)
        except OSError:
            return

    rc, out, _ = wine_run([WINE, "reg", "query", LUCIDA_REG], timeout=15)
    if rc == 0 and b"Lucida Console" in out:
        return  # already registered
    wine_run(
        [
            WINE,
            "reg",
            "add",
            LUCIDA_REG,
            "/v",
            "Lucida Console (TrueType)",
            "/d",
            "lucon.ttf",
            "/f",
        ],
        timeout=15,
    )


def _tree_fingerprint(root: str) -> str | None:
    """SHA-256 over relative paths + contents of a folder's DAT scripts.
    Only .text/.table files are hashed: they carry the fix's logic and
    survive the expand/collapse round-trip unchanged, while node metadata
    (.n/.parm) can legitimately differ after a project save.
    Returns None if the folder does not exist."""
    if not os.path.isdir(root):
        return None
    h = hashlib.sha256()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        for name in sorted(filenames):
            if not (name.endswith(".text") or name.endswith(".table")):
                continue
            full = os.path.join(dirpath, name)
            h.update(os.path.relpath(full, root).encode("utf-8", "surrogateescape"))
            h.update(b"\x00")
            try:
                with open(full, "rb") as f:
                    h.update(f.read())
            except OSError:
                continue
    return h.hexdigest()


def _remove_expansion(toe_path):
    """Remove what toeexpand writes next to a project: a folder and a .toc file."""
    shutil.rmtree(toe_path + ".dir", True)
    try:
        os.remove(toe_path + ".toc")
    except OSError:
        pass


def backup_toe(toe_path):
    """Copy a project to the backup folder before it is modified.

    The name carries a hash of the full path, so two projects with the same
    file name keep separate backups. Returns False if the copy failed.
    """
    path_hash = hashlib.sha256(os.fsencode(os.path.abspath(toe_path))).hexdigest()[:12]
    name = f"{os.path.basename(toe_path)}.{path_hash}.bak"
    try:
        os.makedirs(BACKUP_DIR, exist_ok=True)
        # copyfile, not copy2: the backup's age counts from now (see prune_backups)
        shutil.copyfile(toe_path, os.path.join(BACKUP_DIR, name))
    except OSError as e:
        print(f"  Backup failed, leaving the project untouched: {e}")
        return False
    return True


def prune_backups(max_age_days=30):
    """Delete backups older than ``max_age_days``, like the td-install launcher."""
    limit = time.time() - max_age_days * 86400
    try:
        for entry in os.scandir(BACKUP_DIR):
            if entry.name.endswith(".bak") and entry.is_file(follow_symlinks=False):
                if entry.stat().st_mtime < limit:
                    os.remove(entry.path)
    except OSError:
        pass


def patch_toe(toe_path):
    """Patch a .toe file with wine_ui_fixes.tox."""
    toe_expand = f"{TD_DIR}/bin/toeexpand.exe"
    toe_collapse = f"{TD_DIR}/bin/toecollapse.exe"

    if not all(os.path.isfile(f) for f in [toe_expand, toe_collapse, FIX_FILE]):
        print(
            f"  Patching: missing tools (expand={os.path.isfile(toe_expand)}, "
            f"collapse={os.path.isfile(toe_collapse)}, fix={os.path.isfile(FIX_FILE)})"
        )
        return

    print(f"  Patching: {toe_path}")
    tmp = tempfile.mkdtemp(prefix="td_patch_")
    try:
        _remove_expansion(toe_path)
        _inject_fix(toe_path, toe_expand, toe_collapse, tmp)
    finally:
        _remove_expansion(toe_path)
        shutil.rmtree(tmp, True)


def _inject_fix(toe_path, toe_expand, toe_collapse, tmp):
    """Expand ``toe_path``, add the current fix if needed, and collapse it again."""
    toe_dir = toe_path + ".dir"
    toe_toc = toe_path + ".toc"

    fix_src = os.path.join(tmp, "fix.tox")
    shutil.copy2(FIX_FILE, fix_src)

    rc, _, _ = wine_run([WINE, toe_expand, "z:" + fix_src])
    if rc == -1:
        print("  TIMEOUT expanding fix.tox")
        return

    fix_toc_path = fix_src + ".toc"
    fix_entries = []
    if os.path.isfile(fix_toc_path):
        with open(fix_toc_path) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and line != ".build":
                    fix_entries.append(line)

    fix_dir = fix_src + ".dir"
    fix_fp = _tree_fingerprint(os.path.join(fix_dir, "wine_ui_fixes"))

    rc, _, _ = wine_run([WINE, toe_expand, "z:" + toe_path])
    if rc == -1:
        print("  TIMEOUT expanding target .toe")
        return

    injected_fp = _tree_fingerprint(os.path.join(toe_dir, "wine_ui_fixes"))
    # Version-aware: repatch when missing or when the injected fix differs
    if fix_fp is not None:
        needs_patch = injected_fp != fix_fp
    else:
        needs_patch = injected_fp is None
    _remove_expansion(toe_path)

    if not needs_patch:
        print("  Already patched, skipping.")
        return

    rc, _, _ = wine_run([WINE, toe_expand, "z:" + toe_path])
    if rc == -1 or not os.path.isdir(toe_dir):
        print("  Failed to expand target .toe")
        return

    if not backup_toe(toe_path):
        return

    if os.path.isdir(fix_dir):
        for f in os.listdir(fix_dir):
            src = os.path.join(fix_dir, f)
            dst = os.path.join(toe_dir, f)
            # Replace (not merge) so an outdated injected fix is fully refreshed
            if os.path.lexists(dst):
                if os.path.isdir(dst) and not os.path.islink(dst):
                    shutil.rmtree(dst, ignore_errors=True)
                else:
                    os.remove(dst)
            if os.path.isdir(src):
                shutil.copytree(src, dst, symlinks=True, dirs_exist_ok=True)
            else:
                shutil.copy2(src, dst)

    if fix_entries:
        # Drop stale fix entries from a previous injection first, otherwise
        # duplicate .toc entries corrupt the collapsed .toe (dropped DATs or
        # .2-suffixed duplicates)
        with open(toe_toc) as f:
            toc_lines = [ln for ln in f if "wine_ui_fixes" not in ln]
        with open(toe_toc, "w") as f:
            f.writelines(toc_lines)
        with open(toe_toc, "a") as f:
            for entry in fix_entries:
                f.write(entry + "\n")

    rc, _, _ = wine_run([WINE, toe_collapse, "z:" + toe_path])
    if rc == -1:
        print("  TIMEOUT collapsing .toe (partial state may remain)")

    new_size = os.path.getsize(toe_path)
    print(f"  Patched OK ({new_size} bytes)")


def find_td_exe():
    """Find TouchDesigner.exe in the install dir."""
    for path in [f"{TD_DIR}/bin/TouchDesigner.exe", f"{TD_DIR}/TouchDesigner.exe"]:
        if os.path.isfile(path):
            return path
    for root, dirs, files in os.walk(TD_DIR):
        for f in files:
            if f.lower() == "touchdesigner.exe":
                return os.path.join(root, f)
    return None


def resolve_path(path):
    """Resolve a path that may be a file:// URI or Wine path."""
    if not path:
        return None
    if path.startswith("file://"):
        from urllib.parse import unquote

        path = unquote(path[7:])
    if len(path) > 2 and path[1:3] in (":/", ":\\"):
        path = path[2:]
    return os.path.realpath(path) if os.path.isfile(path) else path


def auto_patch_toe_files():
    """Patch NewProject.toe files and the custom startup file, mirroring the
    bash launcher. Without this, launching TD with no .toe argument would
    never apply the font fix (only the explicit input path was patched)."""
    drive_c = os.path.join(WINE_PREFIX, "drive_c")
    if not os.path.isdir(drive_c):
        return
    for root, _dirs, files in os.walk(drive_c):
        for f in files:
            if f.lower() == "newproject.toe":
                path = os.path.join(root, f)
                if os.path.isfile(path):
                    patch_toe(path)

    # Custom startup file (pref mode 2), same logic as the bash launcher
    pref = os.path.join(
        WINE_PREFIX,
        "drive_c",
        "users",
        "steamuser",
        "AppData",
        "Local",
        "Derivative",
        "TouchDesigner099",
        "pref.txt",
    )
    if not os.path.isfile(pref):
        return
    mode = ""
    fname = ""
    try:
        with open(pref, errors="replace") as f:
            for line in f:
                line = line.rstrip("\r\n")
                parts = line.split("\t")
                if line.startswith("general.startupfilemode") and len(parts) > 1:
                    mode = parts[1].strip()
                elif line.startswith("general.startupfilename") and len(parts) > 1:
                    fname = parts[1].strip()
    except OSError:
        return
    if mode == "2" and fname:
        path = resolve_path(fname)
        if path and os.path.isfile(path):
            patch_toe(path)


def parse_args(argv):
    """Return (TouchDesigner.exe override, project path), either may be None."""
    exe = None
    project = None
    args = list(argv)
    while args:
        arg = args.pop(0)
        if arg == "--exe" or arg.startswith("--exe="):
            exe = arg[len("--exe="):] if "=" in arg else (args.pop(0) if args else "")
            exe = os.path.abspath(os.path.expanduser(exe)) if exe else ""
            if not os.path.isfile(exe):
                print(f"touchdesigner: --exe: file not found: {exe}", file=sys.stderr)
                sys.exit(2)
        elif arg.startswith("-"):
            print(f"touchdesigner: unknown option: {arg}", file=sys.stderr)
            print("Run 'touchdesigner --help' for usage.", file=sys.stderr)
            sys.exit(2)
        elif project is None:
            project = arg
    return exe, project


def run_command(argv):
    """``touchdesigner <command>``: hand it to td-install. Returns if it is not a command."""
    command = argv[0] if argv else ""
    if command in ("install", "update", "uninstall"):
        # pacman owns this install
        hint = {
            "install": "TouchDesigner is already installed, by the touchdesigner-linux package.",
            "update": "Update it with your AUR helper, e.g. paru -Syu",
            "uninstall": "Remove it with: sudo pacman -Rns touchdesigner-linux",
        }[command]
        print(hint)
        sys.exit(0 if command == "install" else 1)
    if command in ("doctor", "selftest", "dpi", "pip", "codemeter"):
        exe = shutil.which("td-install", path=ORIG_ENV.get("PATH")) or "/usr/bin/td-install"
        try:
            env = {**ORIG_ENV, "TD_PROG": "touchdesigner"}
            if command == "selftest":
                env["TD_SELFTEST_LAUNCHER"] = "/usr/bin/touchdesigner"
            os.execve(exe, [exe, *argv], env)
        except OSError as e:
            print(f"touchdesigner: cannot run {exe}: {e}", file=sys.stderr)
            sys.exit(1)


def main():
    run_command(sys.argv[1:])
    if "--help" in sys.argv or "-h" in sys.argv or "--h" in sys.argv:
        print("Usage: touchdesigner [--exe <path>] [.toe file]")
        print("       touchdesigner <command> [...]")
        print()
        print("Launch TouchDesigner (Wine) on Linux.")
        print()
        print("Positional:")
        print("  .toe file        Open a project file")
        print()
        print("Commands:")
        print("  doctor           Check the system and the install")
        print("  selftest         Test rendering inside TD (--quick, --full, --json)")
        print("  dpi [value]      UI scaling: 96, 120, 144, 192 or 'auto'")
        print("  pip <args>       pip for TouchDesigner's Python (pip install numpy)")
        print("  codemeter <args> License dongles and network licenses")
        print()
        print("Options:")
        print("  --exe <path>     Use a specific TouchDesigner.exe")
        print("  --help, -h       Show this help")
        print()
        print("Environment:")
        print("  TD_DPI=<dpi>     UI scaling override: 96, 120, 144, 192 or 'auto'")
        sys.exit(0)

    exe_override, project = parse_args(sys.argv[1:])

    # Back up the user's activated licenses BEFORE anything writes to the
    # prefix (template, package ProgramData, wineboot), and restore them after;
    # otherwise an update (via paru/yay) or wineboot can wipe the activation
    # (see copy_programdata).
    had_license = backup_license()
    setup_prefix()
    copy_programdata()
    is_first_launch = not os.path.isfile(INIT_FLAG)
    ensure_wine_ready()
    ensure_dxvk()
    ensure_core_fonts()
    ensure_lucida_font()
    apply_font_dpi(is_first_launch)
    if had_license:
        restore_license()

    prune_backups()
    input_path = resolve_path(project)
    testing = os.environ.get("TD_SELFTEST_PROJECT") == input_path and bool(input_path)
    if not testing:
        auto_patch_toe_files()
    if (
        not testing
        and input_path
        and os.path.isfile(input_path)
        and input_path.lower().endswith(".toe")
    ):
        patch_toe(input_path)

    td_exe = exe_override or find_td_exe()
    if not td_exe:
        print("Error: TouchDesigner not found")
        sys.exit(1)

    args = [WINE, td_exe]
    if input_path:
        args.append("z:" + input_path)

    # execve drops what is still buffered when stdout is not a terminal
    sys.stdout.flush()
    os.execve(WINE, args, os.environ)


if __name__ == "__main__":
    main()
