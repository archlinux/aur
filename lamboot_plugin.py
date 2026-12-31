"""
LamBoot plugin for archinstall (Arch Linux guided installer).

## How archinstall loads this

archinstall 4.x's plugin loader (`archinstall/lib/plugins.py`)
recognizes plugins in TWO ways:

  1. Installed Python packages declaring an `archinstall.plugin`
     entry point in their setup metadata (auto-discovered at startup).
  2. Files passed explicitly via `archinstall --plugin PATH`.

There is NO filesystem auto-discovery in 4.x — the loader looks ONLY
at `importlib.metadata.entry_points().select(group='archinstall
.plugin')`. The companion `install-archinstall-plugin.sh` writes a
`.dist-info/` directory next to this source file so archinstall sees
the entry point at startup. The AUR `lamboot` PKGBUILD calls that
installer with `PREFIX=$pkgdir`, so `pacman -S lamboot` followed by
`archinstall` (no flags) is a working flow.

The loader requires three module-level things:

  A. `__archinstall__version__: float` — checked against the running
     archinstall's MAJOR.MINOR. Greater values are rejected.
  B. A `Plugin` class (capital P) at module scope. archinstall does
     `Plugin()` at load time and stores the instance in
     `archinstall.plugins`.
  C. Any method on `Plugin` whose name matches a hook is called.

## How it intercepts bootloader installation

This plugin uses the canonical `on_add_bootloader(installer)` hook,
which archinstall calls at the top of `Installer.add_bootloader()`
BEFORE its built-in match-dispatch over the Bootloader enum. If the
hook returns True, archinstall skips its built-in dispatch entirely.

### The bootloader-argument gap

`on_add_bootloader(installer)` receives ONLY the Installer instance.
The bootloader argument is a local in `add_bootloader()` that is
NOT attached to the Installer. So the plugin can't tell from its
arguments which bootloader the operator picked.

Three workarounds, ordered by preference:

A. Frame inspection — walk `inspect.stack()` looking for a frame
   where `bootloader` is a Bootloader enum member. Verified working
   on archinstall 4.3 + Python 3.14. Relies on archinstall using
   `bootloader` as the parameter name (which has been stable since
   the method was introduced).
B. Re-instantiate ArchConfigHandler — re-parses argv + JSON config.
   Heavier but doesn't depend on caller frames.
C. Unconditional True — WRONG; hijacks other bootloader installs.

We use A as primary and B as fallback. If both fail, we return False
(let archinstall's built-in dispatch handle the operator's choice)
rather than incorrectly hijacking the install. The plugin logs
loudly when it falls through both detection paths so the failure
mode is observable.

These decisions follow from the archinstall hook contract: which
hooks to participate in, alternatives considered, and the strategy
for an upstream PR adding bootloader to the hook signature.

## Hooks this plugin participates in

  * `on_register(installer=None)` — fires at plugin load. Extends
    the `Bootloader` enum so 'lamboot' shows up in the TUI menu and
    is accepted by JSON-config installs.
  * `on_add_bootloader(installer)` — fires at the start of
    `add_bootloader()`. Detects whether Lamboot was selected; if so,
    writes archinstall's kernel parameters to the target, installs the
    lamboot package there, runs `lamboot-install --root /mnt --signed
    --no-prompt --json` and returns True. Otherwise returns False.

Spec: ../../../docs/specs/SPEC-LAMBOOT-INSTALLER-PROTOCOL-V1.md
"""

from __future__ import annotations

import gzip
import hashlib
import inspect
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
from enum import Enum
from pathlib import Path
from typing import Any, Optional


# archinstall's plugin loader checks this against MAJOR.MINOR of the
# running archinstall; if our value is greater, the loader refuses to
# load. We declare 4.0 so we work on any archinstall >= 4.0.
__archinstall__version__: float = 4.0

__plugin_name__ = "lamboot"
__plugin_version__ = "0.18.0"
__plugin_author__ = "Lamberson Co <greg@lamco.io>"
__plugin_description__ = (
    "Install LamBoot as the bootloader instead of systemd-boot/GRUB. "
    "Implements archinstall's on_add_bootloader hook."
)

# Sentinel identifying our extended Bootloader enum member.
# Case-insensitive comparison at the hook detection sites. The value is
# capitalized like archinstall's own: Bootloader.from_arg() runs capitalize()
# on what a configuration file says and exits when no member has that value.
LAMBOOT_MEMBER_NAME = "Lamboot"
LAMBOOT_MEMBER_VALUE = "Lamboot"


# ── Logging ────────────────────────────────────────────────────────────
# archinstall 4.5 has its log functions in lib.log, where the one for warnings
# is warn(); before that they were in lib.output. What goes to stderr instead
# isn't in /var/log/archinstall and draws over the menu.
def _archinstall_log(text: str, level: str = "info") -> None:
    for mod_name in ("archinstall.lib.log", "archinstall.lib.output"):
        try:
            mod = __import__(mod_name, fromlist=["info"])
        except ImportError:
            continue
        for name in (level, {"warning": "warn"}.get(level, level), "info"):
            fn = getattr(mod, name, None)
            if callable(fn):
                fn(text)
                return
    print(text, file=sys.stderr, flush=True)


# ── Bootloader enum import — version-portable ──────────────────────────
# archinstall has moved this symbol across releases:
#   2.x:   archinstall.Bootloader                 (top-level alias)
#   3.x:   archinstall.lib.models.bootloader.Bootloader
#   4.x:   archinstall.lib.models.bootloader.Bootloader (no top-level alias)
def _resolve_bootloader_class() -> tuple[Optional[type], Any]:
    for spec in (
        ("archinstall.lib.models.bootloader", "Bootloader"),
        ("archinstall.models.bootloader", "Bootloader"),
        ("archinstall", "Bootloader"),
    ):
        mod_name, attr = spec
        try:
            mod = __import__(mod_name, fromlist=[attr])
            cls = getattr(mod, attr, None)
            if cls is not None and isinstance(cls, type) and issubclass(cls, Enum):
                return cls, mod
        except (ImportError, AttributeError, TypeError):
            continue
    return None, None


# ── Runtime Enum extension ─────────────────────────────────────────────
# Adds Bootloader.Lamboot so the TUI menu shows it AND JSON-config
# installs with "bootloader": "lamboot" validate via Bootloader.from_arg.
# Python's Enum can't be subclassed once it has members; we splice into
# the existing class via the internal-tables hack (stable across CPython
# 3.11–3.14).
def _extend_bootloader_enum(cls: type) -> bool:
    if hasattr(cls, LAMBOOT_MEMBER_NAME):
        return True
    try:
        new_member = object.__new__(cls)
        new_member._name_ = LAMBOOT_MEMBER_NAME
        new_member._value_ = LAMBOOT_MEMBER_VALUE
        # archinstall offers unified kernel images for every boot loader and
        # turns them on by default. It then builds them after this plugin's
        # hook, which skips that part, and doesn't build the initramfs either.
        new_member.has_uki_support = lambda: False
        new_member.is_uefi_only = lambda: True
        cls._member_map_[LAMBOOT_MEMBER_NAME] = new_member
        cls._value2member_map_[LAMBOOT_MEMBER_VALUE] = new_member
        cls._member_names_.append(LAMBOOT_MEMBER_NAME)
        type.__setattr__(cls, LAMBOOT_MEMBER_NAME, new_member)
        return True
    except Exception:
        return False


# ── Bootloader detection (the on_add_bootloader argument gap) ──────────
#
# `on_add_bootloader(self, installer)` receives only the Installer
# instance. The bootloader argument is a local in add_bootloader() that
# is never attached to the Installer. To know which bootloader the
# operator picked we must look elsewhere.
#
# Strategy: try frame inspection first (Option A from the analysis),
# fall back to re-instantiating ArchConfigHandler (Option B). If both
# fail, return None — the caller (on_add_bootloader) will then return
# False to let archinstall's built-in dispatch run.
def _detect_selected_bootloader(bootloader_cls: Optional[type] = None) -> Optional[Any]:
    if bootloader_cls is None:
        bootloader_cls, _ = _resolve_bootloader_class()
    if bootloader_cls is None:
        return None

    # Option A: frame inspection.
    # Walk up the stack looking for a frame with a local named
    # 'bootloader' that's a Bootloader instance. Skip our own frames
    # (everything inside this module) so we don't match ourselves.
    this_file = os.path.abspath(__file__) if "__file__" in globals() else None
    for frame_info in inspect.stack()[1:]:
        f = frame_info.frame
        if this_file and os.path.abspath(f.f_code.co_filename) == this_file:
            continue
        v = f.f_locals.get("bootloader")
        if isinstance(v, bootloader_cls):
            return v

    # Option B: re-instantiate ArchConfigHandler. This re-parses argv
    # and any --config JSON file. Slower but doesn't depend on caller
    # frames. Last-resort because it has side effects (--help would
    # exit, etc.) — we guard against that by only invoking if frame
    # inspection failed AND we're clearly inside an archinstall run
    # (sys.argv[0] mentions archinstall).
    if any("archinstall" in (arg or "") for arg in sys.argv):
        try:
            from archinstall.lib.args import ArchConfigHandler  # type: ignore
            handler = ArchConfigHandler()
            cfg = handler.config
            blc = getattr(cfg, "bootloader_config", None)
            if blc is not None:
                v = getattr(blc, "bootloader", None)
                if isinstance(v, bootloader_cls):
                    return v
        except Exception:
            pass

    return None


def _add_bootloader_argument(name: str) -> Any:
    """An argument of the add_bootloader() call that's running, which the hook
    isn't handed."""
    for f in inspect.stack()[1:]:
        if f.frame.f_code.co_name == "add_bootloader":
            return f.frame.f_locals.get(name)
    return None


def _uki_requested() -> bool:
    """Whether archinstall was told to build unified kernel images. The menu
    doesn't offer them with LamBoot, but a configuration file can ask."""
    return _add_bootloader_argument("uki_enabled") is True


# ── Kernel command line ────────────────────────────────────────────────
def _write_kernel_cmdline(installer: Any) -> None:
    """Put the parameters archinstall gives its own boot loaders into the
    target's /etc/kernel/cmdline, which lamboot-install reads at this install
    and at every later update. Only archinstall knows how the target opens an
    encrypted or LVM root, resumes from swap and so on."""
    params_of = getattr(installer, "_get_kernel_params", None)
    root_of = getattr(installer, "_get_root", None)
    root = root_of() if callable(root_of) else None
    if not callable(params_of) or root is None:
        _archinstall_log(
            "[lamboot] this archinstall doesn't offer its kernel parameters; "
            "lamboot-install derives them from the mounted root",
            "warning",
        )
        return
    # An error here would stop archinstall's own boot loaders too. Going on
    # with a derived line could leave an encrypted system that doesn't start.
    line = " ".join(params_of(root))
    path = Path(installer.target) / "etc/kernel/cmdline"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n")
    _archinstall_log(f"[lamboot] kernel command line: {line}")


# ── The package on the target ──────────────────────────────────────────
# Files that no package owns block "pacman -S lamboot-bin" later and are never
# updated, so the target gets the package the installation medium has.
_PACKAGE_NAMES = ("lamboot-bin", "lamboot")
_TARGET_CACHE = "var/cache/pacman/pkg"


def _output(*cmd: str) -> str:
    """A command's standard output, or nothing if it failed."""
    try:
        r = subprocess.run(list(cmd), text=True, capture_output=True, timeout=600)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return r.stdout if r.returncode == 0 else ""


def _checked(*cmd: str) -> None:
    r = subprocess.run(list(cmd), text=True, capture_output=True, timeout=600)
    if r.returncode != 0:
        tail = (r.stdout + r.stderr).strip()[-600:]
        raise RuntimeError(f"{' '.join(cmd)} returned {r.returncode}: {tail}")


def _desc_fields(path: Path) -> dict[str, list[str]]:
    """A desc or files entry of pacman's local database."""
    fields: dict[str, list[str]] = {}
    name = None
    for line in path.read_text().splitlines():
        if line.startswith("%") and line.endswith("%"):
            name = line.strip("%")
            fields[name] = []
        elif line and name:
            fields[name].append(line)
    return fields


def _mtree_entries(path: Path) -> list[tuple[str, dict[str, str]]]:
    entries = []
    defaults: dict[str, str] = {}
    with gzip.open(path, "rt") as mtree:
        for line in mtree:
            words = line.split()
            if not words or words[0].startswith("#"):
                continue
            keys = dict(w.split("=", 1) for w in words[1:] if "=" in w)
            if words[0] == "/set":
                defaults.update(keys)
            elif words[0].startswith("./"):
                # mtree writes a space and other such bytes as \ooo.
                raw = re.sub(
                    rb"\\([0-7]{3})",
                    lambda m: bytes([int(m[1], 8)]),
                    words[0][2:].encode(),
                )
                entries.append((os.fsdecode(raw), {**defaults, **keys}))
    return entries


def _rebuild_package(name: str, directory: Path) -> Path:
    """Make a package file again from an installed package: its files as they
    are on this system, with the modes, owners and times its .MTREE records."""
    dbpath = Path(_output("pacman-conf", "DBPath").strip() or "/var/lib/pacman")
    for entry in sorted((dbpath / "local").glob(f"{name}-*")):
        desc = _desc_fields(entry / "desc")
        if desc.get("NAME") == [name]:
            break
    else:
        raise RuntimeError(f"no entry for {name} in {dbpath}/local")

    info = []
    for field, key in (
        ("NAME", "pkgname"), ("BASE", "pkgbase"), ("VERSION", "pkgver"),
        ("DESC", "pkgdesc"), ("URL", "url"), ("BUILDDATE", "builddate"),
        ("PACKAGER", "packager"), ("SIZE", "size"), ("ARCH", "arch"),
        ("LICENSE", "license"), ("GROUPS", "group"), ("REPLACES", "replaces"),
        ("CONFLICTS", "conflict"), ("PROVIDES", "provides"),
        ("DEPENDS", "depend"), ("OPTDEPENDS", "optdepend"), ("XDATA", "xdata"),
    ):
        info += [f"{key} = {value}" for value in desc.get(field, [])]
    for line in _desc_fields(entry / "files").get("BACKUP", []):
        info.append(f"backup = {line.split(chr(9))[0]}")

    package = directory / f"{name}-{desc['VERSION'][0]}-{desc['ARCH'][0]}.pkg.tar.gz"

    mtree = _mtree_entries(entry / "mtree")
    # pacman keeps .INSTALL in its database and -Qkk checks that file's time too.
    times = {path: int(float(keys["time"])) for path, keys in mtree}

    def add(tar: tarfile.TarFile, path: str, data: bytes) -> None:
        member = tarfile.TarInfo(path)
        member.size = len(data)
        member.mtime = times.get(path, 0)
        tar.addfile(member, io.BytesIO(data))

    with tarfile.open(package, "w:gz", compresslevel=1) as tar:
        add(tar, ".PKGINFO", ("\n".join(info) + "\n").encode())
        if (entry / "install").exists():
            add(tar, ".INSTALL", (entry / "install").read_bytes())
        add(tar, ".MTREE", (entry / "mtree").read_bytes())
        for path, keys in mtree:
            if path in (".PKGINFO", ".BUILDINFO", ".INSTALL", ".CHANGELOG"):
                continue
            member = tarfile.TarInfo(path)
            member.mode = int(keys["mode"], 8)
            member.uid, member.gid = int(keys["uid"]), int(keys["gid"])
            member.mtime = int(float(keys["time"]))
            source = Path("/") / path
            if keys["type"] == "dir":
                member.type = tarfile.DIRTYPE
                tar.addfile(member)
            elif keys["type"] == "link":
                member.type = tarfile.SYMTYPE
                member.linkname = os.readlink(source)
                tar.addfile(member)
            else:
                data = source.read_bytes()
                digest = keys.get("sha256digest")
                if digest and hashlib.sha256(data).hexdigest() != digest:
                    raise RuntimeError(f"{source} was changed after the package was installed")
                member.size = len(data)
                tar.addfile(member, io.BytesIO(data))
    return package


def _cached_package(name: str) -> Optional[Path]:
    """The package file of the installed version, if a cache still has it."""
    version = _output("pacman", "-Q", name).split()[-1:]
    if not version:
        return None
    for cache in _output("pacman-conf", "CacheDir").split():
        for arch in (os.uname().machine, "any"):
            for found in sorted(Path(cache).glob(f"{name}-{version[0]}-{arch}.pkg.tar*")):
                if not found.name.endswith((".sig", ".part")):
                    return found
    return None


def _install_package_file(target: str, make) -> None:
    """pacman -U in the target of the file that make(directory) returns, with
    the dependencies from the target's repositories."""
    cache = Path(target) / _TARGET_CACHE
    cache.mkdir(parents=True, exist_ok=True)
    before = set(cache.iterdir())
    try:
        package = make(cache)
        _checked(
            "arch-chroot", target, "pacman", "-U", "--noconfirm", "--needed",
            f"/{_TARGET_CACHE}/{package.name}",
        )
    finally:
        for new in set(cache.iterdir()) - before:
            if new.name.startswith(_PACKAGE_NAMES):
                new.unlink()


def _copy_into(source: Path, directory: Path) -> Path:
    return Path(shutil.copy2(source, directory / source.name))


def _install_lamboot_package(target: str) -> Optional[str]:
    """Install lamboot-bin or lamboot into the target by the best way there
    is. Returns the package's name, or None if no way worked."""
    def log(msg: str, level: str = "info") -> None:
        _archinstall_log(f"[lamboot] package: {msg}", level)

    installed = _output("pacman", "-Qq").split()
    name = next((n for n in _PACKAGE_NAMES if n in installed), None)
    ways = []
    if name:
        cached = _cached_package(name)
        if cached:
            ways.append((name, f"the package file {cached}",
                         lambda: _install_package_file(target, lambda d: _copy_into(cached, d))))
        ways.append((name, f"the files of the {name} installed here",
                     lambda: _install_package_file(target, lambda d: _rebuild_package(name, d))))
    else:
        log("neither lamboot-bin nor lamboot is installed on this medium")
    for offered in ([name] if name else _PACKAGE_NAMES):
        if _output("pacman", "-Si", offered):
            # -G and -M: The target's keyring and mirror list stay as they are.
            ways.append((offered, f"a repository configured here ({offered})",
                         lambda o=offered: _checked("pacstrap", "-G", "-M", target, o, "--needed")))
            break

    for package, what, install in ways:
        log(f"installing {package} from {what}")
        try:
            install()
        except (OSError, RuntimeError, KeyError, ValueError, subprocess.TimeoutExpired) as e:
            log(f"that didn't work: {e}", "warning")
            continue
        try:
            _checked("pacman", "--root", target, "-Qkk", package)
            log(f"{package} is installed in the target and pacman -Qkk finds nothing wrong")
        except RuntimeError as e:
            log(f"{package} is installed, but its check failed: {e}", "warning")
        return package
    return None


def _is_lamboot(v: Any) -> bool:
    """Case-insensitive name/value match. Robust to enum members
    obtained via any import path."""
    if v is None:
        return False
    name = getattr(v, "name", None)
    if isinstance(name, str) and name.lower() == LAMBOOT_MEMBER_NAME.lower():
        return True
    value = getattr(v, "value", None) or str(v)
    return str(value).strip().lower() == LAMBOOT_MEMBER_VALUE.lower()


# ── Lamboot install runner ─────────────────────────────────────────────
def _run_lamboot_install(installer: Any, log_fn=None) -> bool:
    """Locate and run lamboot-install --root <target> with JSON output
    streamed back to archinstall's logger. Returns True on success or
    partial-success (rc 0 or 2), raises RuntimeError on hard failure.

    log_fn: optional callable(text, level=str) for logging. Falls back
    to archinstall's lib.output or stderr."""
    target = Path(getattr(installer, "target", "/mnt"))

    def _log(msg, level="info"):
        text = f"[lamboot] {msg}"
        if log_fn is not None:
            try:
                log_fn(text, level=level)
                return
            except Exception:
                pass
        _archinstall_log(text, level)

    # Locate lamboot-install: live env PATH first, target rootfs second.
    bin_path = shutil.which("lamboot-install")
    if not bin_path:
        candidate = target / "usr" / "bin" / "lamboot-install"
        if candidate.exists():
            bin_path = str(candidate)
    if not bin_path:
        msg = (
            "lamboot-install not found on PATH in the live env nor at "
            f"{target}/usr/bin/lamboot-install. Either: (a) install the "
            "'lamboot' AUR package in the live env before running "
            "archinstall, OR (b) add 'lamboot' to additional packages "
            "so pacstrap pulls it into the target rootfs."
        )
        _log(msg, level="error")
        raise RuntimeError(msg)

    cmd = [
        bin_path,
        "--root", str(target),
        "--signed",
        "--no-prompt",
        "--json",
    ]
    _log(f"running: {' '.join(cmd)}")

    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1,
    )
    last_event: dict = {}
    assert proc.stdout is not None
    for raw in proc.stdout:
        raw = raw.rstrip("\n")
        if not raw:
            continue
        try:
            ev = json.loads(raw)
        except json.JSONDecodeError:
            _log(raw, level="warning")
            continue
        kind = ev.get("event", "?")
        if kind == "error":
            _log(f"ERROR: {ev.get('msg', '')}", level="error")
        elif kind == "warning":
            _log(f"WARN: {ev.get('msg', '')}", level="warning")
        elif kind in {"phase_start", "phase_end"}:
            _log(
                f"{kind} {ev.get('phase', '?')} "
                f"{ev.get('status', '')}".rstrip(),
                level="debug",
            )
        elif kind == "done":
            last_event = ev
            _log(
                f"done exit_name={ev.get('exit_name', '?')} "
                f"exit_code={ev.get('exit_code', '?')}"
            )
        elif kind in {
            "mok_enrollment_deferred",
            "uefi_entry_deferred",
            "shim_retain_protocol_deferred",
            "first_boot_script_staged",
        }:
            _log(
                f"DEFER {kind}: "
                f"{ev.get('reason', '') or ev.get('script', '')}",
                level="warning",
            )
        else:
            _log(f"{kind} {ev}", level="debug")

    rc = proc.wait()
    if rc == 0:
        _log("install OK (rc=0)")
        return True
    elif rc == 2:
        _log(
            "install partial (rc=2) — NVRAM/MOK operations deferred to "
            "first boot, see /etc/lamboot/first-boot-nvram.sh",
            level="warning",
        )
        return True
    else:
        exit_name = last_event.get("exit_name", f"rc={rc}")
        _log(f"install FAILED ({exit_name}); see archinstall log", level="error")
        raise RuntimeError(f"lamboot-install failed: rc={rc}, exit_name={exit_name}")


# ── Loose copy, when no way to install the package worked ──────────────
#
# The kernel hook runs lamboot-install --update in the installed system, so it
# has to be there. No package owns these copies: They're never updated, and
# pacman refuses to install lamboot-bin over them without --overwrite.

# Files that must land in the chroot for first-boot + future kernel
# updates to work. Source paths are the live env's locations (where the
# AUR pkg install or install-archinstall-plugin.sh put them).
#
# Sources are tried in order; the first one that exists is used.
# (host-source-candidates, chroot-target, mode, optional)
_TOOLKIT_FILES = [
    (["/usr/bin/lamboot-install"],
     "usr/bin/lamboot-install", 0o755, False),
    (["/usr/lib/lamboot/esp-deploy.sh"],
     "usr/lib/lamboot/esp-deploy.sh", 0o755, False),
    # Bug 2 — mark-success.service. Without it the LamBootState NVRAM
    # var is never flipped to BootedOK and the crash counter climbs
    # monotonically.
    (["/usr/lib/systemd/system/lamboot-mark-success.service",
      "/usr/share/lamboot/systemd/lamboot-mark-success.service"],
     "usr/lib/systemd/system/lamboot-mark-success.service", 0o644, False),
    # Bug 5 — host-sampler service + timer (runtime metrics).
    (["/usr/lib/systemd/system/lamboot-host-sampler.service",
      "/usr/share/lamboot/systemd/lamboot-host-sampler.service"],
     "usr/lib/systemd/system/lamboot-host-sampler.service", 0o644, True),
    (["/usr/lib/systemd/system/lamboot-host-sampler.timer",
      "/usr/share/lamboot/systemd/lamboot-host-sampler.timer"],
     "usr/lib/systemd/system/lamboot-host-sampler.timer", 0o644, True),
    (["/usr/bin/lamboot-host-sampler"],
     "usr/bin/lamboot-host-sampler", 0o755, True),
    # Bug 3 — pacman alpm hook so future kernel updates refresh BLS.
    (["/usr/share/libalpm/hooks/95-lamboot.hook",
      "/usr/share/lamboot/aur/95-lamboot.hook"],
     "usr/share/libalpm/hooks/95-lamboot.hook", 0o644, False),
    # The BootOrder guard, which the target's first-boot and later --update
    # runs look for under /usr/share/lamboot.
    (["/usr/share/lamboot/lamboot-bootorder-guard"],
     "usr/share/lamboot/lamboot-bootorder-guard", 0o755, False),
]

# Directories that must be present in the chroot (mirrors lamboot AUR
# package's /usr/share/lamboot/ layout — used by lamboot-install at
# runtime to find EFI artifacts to copy to the ESP).
_TOOLKIT_DIRS = [
    "/usr/share/lamboot/EFI",
    "/usr/share/lamboot/kernel-install",
    "/usr/share/lamboot/kernel-hooks",
    # The guard's boot-time unit, which lamboot-install installs from here
    # on the target's first boot. The pacman hook is copied to its final
    # path above, and lamboot-install leaves it alone there.
    "/usr/share/lamboot/systemd",
]

# Bug 1 — packages that lamboot-install needs at runtime that archinstall's
# core pacstrap doesn't pull. Conditional ones added based on storage shape
# inspected at hook time.
_REQUIRED_CHROOT_PKGS = ["efibootmgr"]
_LVM_PKGS = ["lvm2"]
_LUKS_PKGS = ["cryptsetup"]

# Bug 2/5 — units to enable inside the chroot via systemctl --root after
# files are staged. (unit_name, optional)
_TOOLKIT_UNITS_TO_ENABLE = [
    ("lamboot-mark-success.service", False),
    ("lamboot-host-sampler.timer", True),
]


def _root_device(target: Any) -> str:
    """The device of the filesystem mounted at target, as lsblk takes it."""
    import subprocess

    # --target and the last line give the topmost mount: A plain
    # "findmnt PATH" also prints the autofs mount under an automounted one.
    lines = subprocess.run(
        ["findmnt", "-n", "-o", "SOURCE", "--target", str(target)],
        check=True, text=True, capture_output=True,
    ).stdout.strip().splitlines()
    if not lines:
        return ""
    # A btrfs source reads "device[/@subvolume]".
    return lines[-1].split("[", 1)[0]


def _pacstrap_chroot_packages(installer: Any, log_fn=None) -> None:
    """Bug 1 fix — install efibootmgr (always) + lvm2/cryptsetup
    (conditionally, based on actual root layout) into the chroot before
    lamboot-install runs against it. archinstall does not always pull
    these for us: if the operator picks plain btrfs root with no LUKS,
    lvm2 + cryptsetup are absent; even efibootmgr is only sometimes
    pacstrap'd depending on operator selections."""
    import subprocess

    target = getattr(installer, "target", "/mnt")

    def _log(msg: str, level: str = "info") -> None:
        text = f"[lamboot] pacstrap: {msg}"
        if log_fn:
            try:
                log_fn(text, level=level)  # type: ignore
                return
            except TypeError:
                pass
        print(text, file=sys.stderr, flush=True)

    pkgs = list(_REQUIRED_CHROOT_PKGS)

    # Detect LVM / LUKS by walking findmnt against the target.
    try:
        out = _root_device(target)
        if out:
            # Resolve via lsblk to surface stack: btrfs → crypto_LUKS →
            # LVM2_member → underlying disk.
            lsblk = subprocess.run(
                ["lsblk", "-no", "TYPE", "-s", out],
                check=False, text=True, capture_output=True,
            ).stdout
            types = {t.strip() for t in lsblk.splitlines() if t.strip()}
            if "lvm" in types or "LVM2_member" in types:
                pkgs.extend(_LVM_PKGS)
            if "crypt" in types or "crypto_LUKS" in types:
                pkgs.extend(_LUKS_PKGS)
    except Exception as e:  # noqa: BLE001
        _log(f"could not inspect root stack ({e}); pacstrapping lvm2+cryptsetup defensively", "warning")
        pkgs.extend(_LVM_PKGS)
        pkgs.extend(_LUKS_PKGS)

    # Deduplicate while preserving order.
    seen: set[str] = set()
    pkgs = [p for p in pkgs if not (p in seen or seen.add(p))]

    _log(f"pacstrap {target} {' '.join(pkgs)} (--needed)")

    # archinstall provides pacstrap via SysCommand or
    # installer.add_additional_packages — but we want it BEFORE
    # add_bootloader returns so lamboot-install (run next) finds the bins.
    # Use arch-chroot pacman -S --needed because pacstrap with --needed is
    # the safer composition: pulls the pkg only if not already present.
    try:
        result = subprocess.run(
            ["arch-chroot", target, "pacman", "-S", "--needed", "--noconfirm"] + pkgs,
            text=True, capture_output=True, timeout=300,
        )
        if result.returncode == 0:
            _log("packages installed OK")
        else:
            _log(
                f"pacman returned {result.returncode}; output: "
                f"{(result.stdout or '')[-400:]} | stderr: {(result.stderr or '')[-400:]}",
                "warning",
            )
    except subprocess.TimeoutExpired:
        _log("pacman timed out after 5min", "error")
    except FileNotFoundError:
        _log("arch-chroot not found in live env; cannot pacstrap pkgs into chroot", "error")
    except Exception as e:  # noqa: BLE001
        _log(f"pacstrap failed: {e}", "warning")


def _enable_chroot_unit(target: str, unit: str, log_fn=None) -> bool:
    """systemctl --root <target> enable <unit>. Returns True on success."""
    import subprocess

    def _log(msg: str, level: str = "info") -> None:
        text = f"[lamboot] enable-unit: {msg}"
        if log_fn:
            try:
                log_fn(text, level=level)  # type: ignore
                return
            except TypeError:
                pass
        print(text, file=sys.stderr, flush=True)

    try:
        r = subprocess.run(
            ["systemctl", f"--root={target}", "enable", unit],
            text=True, capture_output=True, timeout=30,
        )
        if r.returncode == 0:
            _log(f"enabled {unit}")
            return True
        _log(
            f"systemctl --root enable {unit} returned {r.returncode}: "
            f"{r.stderr.strip() or r.stdout.strip()}",
            "warning",
        )
        return False
    except Exception as e:  # noqa: BLE001
        _log(f"systemctl --root enable {unit} raised: {e}", "warning")
        return False


def _bootstrap_host_toolkit(installer: Any, log_fn=None) -> None:
    """Copy the live env's lamboot host-side files into the chroot. Best
    effort: Failures are logged and don't stop the install."""
    import os
    import shutil

    target = getattr(installer, "target", "/mnt")

    def _log(msg: str, level: str = "info") -> None:
        text = f"[lamboot] toolkit-bootstrap: {msg}"
        if log_fn:
            try:
                log_fn(text, level=level)  # type: ignore
                return
            except TypeError:
                pass
        # Fallback to print
        print(text, file=sys.stderr, flush=True)

    copied = 0
    for srcs, rel, mode, optional in _TOOLKIT_FILES:
        src = next((s for s in srcs if os.path.exists(s)), None)
        if not src:
            level = "warning" if optional else "error"
            _log(f"source missing: tried {srcs} (skipping)", level)
            continue
        dst = os.path.join(target, rel)
        try:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
            os.chmod(dst, mode)
            copied += 1
        except Exception as e:  # noqa: BLE001 — log + continue
            _log(f"copy {src} → {dst} failed: {e}", "warning")

    for src in _TOOLKIT_DIRS:
        if not os.path.isdir(src):
            _log(f"source dir missing: {src} (skipping)", "warning")
            continue
        rel = src.lstrip("/")
        dst = os.path.join(target, rel)
        try:
            shutil.copytree(src, dst, dirs_exist_ok=True)
            copied += 1
        except Exception as e:  # noqa: BLE001
            _log(f"copytree {src} → {dst} failed: {e}", "warning")

    # Stage the kernel-install plugin at the canonical search path. Note
    # that on Arch the `linux` pkg's mkinitcpio hook does not invoke
    # kernel-install, so this is mostly inert on Arch — the pacman alpm
    # hook (95-lamboot.hook, copied above) is what actually fires on
    # kernel update. We still ship the kernel-install plugin so distros
    # that DO use kernel-install (Fedora, Debian, derived) work the same.
    plugin_src = "/usr/share/lamboot/kernel-install/90-lamboot.install"
    plugin_dst = os.path.join(target, "usr/lib/kernel/install.d/90-lamboot.install")
    if os.path.exists(plugin_src):
        try:
            os.makedirs(os.path.dirname(plugin_dst), exist_ok=True)
            shutil.copy2(plugin_src, plugin_dst)
            os.chmod(plugin_dst, 0o755)
            copied += 1
        except Exception as e:  # noqa: BLE001
            _log(f"kernel-install plugin copy failed: {e}", "warning")

    # Bug 7 — preserve a copy of this plugin file on the installed system
    # so the install version is auditable post-hoc.
    try:
        self_path = os.path.abspath(__file__) if "__file__" in globals() else None
        if self_path and os.path.exists(self_path):
            preserved = os.path.join(
                target,
                "usr/share/lamboot/installers/archinstall/lamboot_plugin.py",
            )
            os.makedirs(os.path.dirname(preserved), exist_ok=True)
            shutil.copy2(self_path, preserved)
            os.chmod(preserved, 0o644)
            copied += 1
    except Exception as e:  # noqa: BLE001
        _log(f"plugin self-preserve failed: {e}", "warning")

    # Bugs 2 + 5 — enable units inside the chroot.
    for unit, optional in _TOOLKIT_UNITS_TO_ENABLE:
        if not _enable_chroot_unit(target, unit, log_fn=log_fn):
            level = "warning" if optional else "error"
            _log(f"enable {unit} failed", level)

    _log(f"staged {copied} toolkit item(s) into {target}")


# ── Plugin class — archinstall instantiates Plugin() at load time ──────
class Plugin:
    """archinstall plugin entry point. Class name MUST be `Plugin`
    (capital P) — `archinstall.lib.plugins.load_plugin()` does
    `getattr(module, 'Plugin')()` and stores the instance in
    `archinstall.plugins` keyed by module name.

    archinstall hooks fire via `hasattr(plugin, 'on_X')` checks. Any
    on_* method we define here is callable from archinstall's install
    flow."""

    def __init__(self) -> None:
        self._bootloader_cls: Optional[type] = None
        self._registered: bool = False

    # ── on_register ──────────────────────────────────────────────────
    # Fires when archinstall loads the plugin. Extends the Bootloader
    # enum so the TUI menu shows 'lamboot' and JSON-config validates
    # the value. The actual install logic is in on_add_bootloader.
    def on_register(self, installer: Any = None) -> None:
        cls, _mod = _resolve_bootloader_class()
        if cls is None:
            self._log(
                "archinstall.Bootloader not importable; TUI menu will "
                "NOT show a Lamboot option, and JSON-config 'bootloader'"
                " = 'lamboot' will fail validation.",
                level="warning",
            )
            return
        self._bootloader_cls = cls
        if _extend_bootloader_enum(cls):
            self._registered = True
            self._log(
                f"Bootloader.{LAMBOOT_MEMBER_NAME} registered "
                f"(archinstall.{cls.__module__}.{cls.__name__})"
            )
        else:
            self._log(
                "could not extend the Bootloader enum at runtime; "
                "TUI menu will NOT show a Lamboot option.",
                level="warning",
            )

    # archinstall 4.x calls on_load instead of on_register in some
    # paths; alias them so we work either way.
    on_load = on_register

    # ── on_add_bootloader (the canonical hook for our purpose) ───────
    # Fires at the TOP of Installer.add_bootloader() — BEFORE the
    # built-in match dispatch. Returns True to signal "I handled it,
    # skip archinstall's built-in install" or False to let archinstall
    # proceed normally.
    #
    # IMPORTANT: archinstall calls this hook on EVERY plugin loaded,
    # for EVERY bootloader install. We must self-identify based on the
    # operator's actual selection. The hook receives only the Installer
    # — we detect Lamboot via frame inspection (Option A) with
    # ArchConfigHandler fallback (Option B). See module docstring.
    def on_add_bootloader(self, installer: Any) -> bool:
        selected = _detect_selected_bootloader(self._bootloader_cls)
        if selected is None:
            self._log(
                "on_add_bootloader: could not determine the operator's "
                "bootloader selection from caller frame OR "
                "ArchConfigHandler. Returning False so archinstall's "
                "built-in dispatch handles whatever was picked. (If you "
                "see this when you intended Lamboot, file a bug — the "
                "frame-inspection technique relies on archinstall "
                "naming the parameter 'bootloader'.)",
                level="warning",
            )
            return False

        if not _is_lamboot(selected):
            # Not our bootloader — let archinstall handle it.
            return False

        self._log(
            f"on_add_bootloader: Lamboot selected; running lamboot-install "
            f"--root {getattr(installer, 'target', '/mnt')}"
        )
        log_fn = _archinstall_log

        # Bug 1 — pacstrap efibootmgr (+ lvm2/cryptsetup if applicable)
        # into the chroot BEFORE lamboot-install runs against it.
        # archinstall's pacstrap does not always pull these for us:
        # depending on the operator's selections, efibootmgr can be
        # absent — and Phase 6 of lamboot-install then defers to a
        # first-boot script that itself can't reach efibootmgr.
        _pacstrap_chroot_packages(installer, log_fn=log_fn)

        # With unified kernel images requested, archinstall leaves the
        # initramfs to the step this hook replaces. Without it the target has
        # none with the hooks an encrypted or LVM root needs.
        if _uki_requested():
            self._log(
                "unified kernel images aren't built with LamBoot; building the "
                "normal initramfs instead",
                level="warning",
            )
            if not installer.mkinitcpio(["-P"]):
                raise RuntimeError("mkinitcpio failed; the target would have no usable initramfs")

        # archinstall sets up Plymouth in the step this hook replaces, and
        # that adds to the kernel parameters.
        plymouth = _add_bootloader_argument("plymouth")
        if plymouth is not None and hasattr(installer, "_install_plymouth"):
            installer._install_plymouth(plymouth)

        _write_kernel_cmdline(installer)

        # Before lamboot-install, which looks for the pacman hook in the target.
        target = str(getattr(installer, "target", "/mnt"))
        if _install_lamboot_package(target) is None:
            self._log(
                "no lamboot package could be installed into the target; copying "
                "the files. pacman doesn't know them and won't update them. To "
                "change that later: pacman -S --overwrite '/usr/*' lamboot-bin",
                level="warning",
            )
            _bootstrap_host_toolkit(installer, log_fn=log_fn)

        _run_lamboot_install(installer, log_fn=log_fn)
        return True

    # ── Logging shim ─────────────────────────────────────────────────
    def _log(self, msg: str, level: str = "info") -> None:
        _archinstall_log(f"[lamboot] {msg}", level)


# ── Eager Enum extension at module-import time ─────────────────────────
# archinstall.lib.plugins.load_plugin() imports this module, then calls
# Plugin() to get the instance. on_register fires lazily — by then the
# TUI menu may already have built its option list from the unmodified
# enum. Extending at import time guarantees the new member is present
# before any menu construction. Idempotent — on_register also calls
# _extend_bootloader_enum which short-circuits if already extended.
try:
    _bl_cls, _ = _resolve_bootloader_class()
    if _bl_cls is not None:
        _extend_bootloader_enum(_bl_cls)
except Exception:
    pass


# Module-level alias for loaders that import the file directly and look
# for a `plugin` instance rather than instantiating Plugin().
plugin = Plugin()
