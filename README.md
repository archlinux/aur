# archinstall plugin: lamboot

Python plugin that wires `lamboot-install` into [archinstall][archinstall], the
official Arch Linux guided installer.

[archinstall]: https://github.com/archlinux/archinstall

## What it does

1. Registers `Lamboot` as an additional `Bootloader` choice in archinstall's menu
   and in its configuration files (`"bootloader": "Lamboot"`).
2. When the operator picks it, the plugin's `on_add_bootloader` hook takes the
   place of archinstall's own boot loader step, after the base system is in the
   target. In this order it:
   - installs `efibootmgr` into the target, with `lvm2` and `cryptsetup` for an
     LVM or encrypted root,
   - writes archinstall's kernel parameters to the target's `/etc/kernel/cmdline`,
   - installs the LamBoot package into the target,
   - runs `lamboot-install --root /mnt --signed --no-prompt --json`.
3. Forwards lamboot-install's JSON events
   (`docs/specs/SPEC-LAMBOOT-INSTALLER-PROTOCOL-V1.md`) to archinstall's log.
   Exit code 0 is success, 2 (firmware entry left for the first start) is a
   warning, and anything else stops the installation.

## Kernel command line

The line is the one archinstall computes for its own boot loaders: The root by
`PARTUUID` or as a mapper device, `cryptdevice=` or `rd.luks.*`, `resume=`,
`zswap.enabled=0`, `rootflags=`, `rootfstype=`, and `quiet splash` with Plymouth.
lamboot-install reads it at this installation and at every later update, so
change `/etc/kernel/cmdline` to change the parameters. If an archinstall doesn't
offer the parameters, lamboot-install derives a line from the mounted root. An
error while archinstall computes them stops the installation, as it would with
systemd-boot.

## The package on the target

The target gets the package installed on the installation medium, `lamboot-bin`
or `lamboot`, so pacman and AUR helpers know its files and update them. The
plugin takes the first of these that works:

1. The package file of the installed version from pacman's cache.
2. The package made again from the installed one: Its files, with the modes,
   owners and times that pacman recorded. A file changed or missing since the
   installation rules this out.
3. `pacstrap` from a repository configured on the medium that has the package,
   for example `pacman.lamco.ai`. The repository isn't added to the target.
4. Copies of the files. pacman doesn't know them and never updates them. To
   install the package later:
   `pacman -S --overwrite '/usr/*' lamboot-bin`.

The log says which one it was. The first three are checked with `pacman -Qkk`.

## Supported versions

archinstall 4.0 to 4.5. `tests/check_real_archinstall.py` checks the plugin against
the archinstall Arch ships and every earlier 4.x release, in CI through
`tools/ci/package-smoke.sh archinstall`. With 3.x LamBoot doesn't show up in the menu.

archinstall's unified kernel images aren't available with LamBoot: The menu doesn't offer
them, and when a configuration file asks for them, the normal initramfs is built instead.

## Install paths and loading

archinstall 4.x has ONE auto-discovery path: Python
`importlib.metadata.entry_points()` under group `archinstall.plugin`.
No filesystem directory is scanned automatically. To make `archinstall`
load the plugin without a `--plugin` CLI flag, the plugin must be
registered as a Python package with the entry point declared.

This directory ships two install paths that both produce the entry
point registration:

### 1. AUR / pacman install (production path)

```sh
yay -S lamboot-archinstall   # from the AUR; brings lamboot-bin
archinstall                  # no flags, Lamboot appears in the Bootloader menu
```

The `lamboot-archinstall` PKGBUILD's `package()` runs
`install-archinstall-plugin.sh` against `$pkgdir`, writing the
`.dist-info/` directory next to `lamboot_plugin.py` in the package's
site-packages. When pacman installs the package on the target, the
entry point becomes immediately visible to archinstall's loader.

### 2. Live ISO (no AUR install)

The archiso live ISO ships archinstall but not pip. The pip-free
installer script handles this:

```sh
# Stage the plugin source + installer on the live ISO
curl -fsSLo /tmp/lamboot_plugin.py \
    https://raw.githubusercontent.com/lamco-admin/lamboot/main/packaging/installers/archinstall/lamboot_plugin.py
curl -fsSLo /tmp/install-archinstall-plugin.sh \
    https://raw.githubusercontent.com/lamco-admin/lamboot/main/packaging/installers/archinstall/install-archinstall-plugin.sh
chmod +x /tmp/install-archinstall-plugin.sh

# Run the installer — writes .dist-info/ into the running Python's
# site-packages and verifies the entry point is visible.
(cd /tmp && SCRIPT_DIR=/tmp ./install-archinstall-plugin.sh)

# Then run archinstall normally — lamboot is in the Bootloader menu
archinstall
```

### 3. pip-installable (development / local testing)

The directory is a valid Python package:

```sh
pip install --break-system-packages ./packaging/installers/archinstall/
```

(`--break-system-packages` only needed on PEP 668 distros; in a venv
it's not required.)

### Why the .dist-info dance instead of just dropping a file

`/usr/share/archinstall/plugins/*.py` is NOT scanned by archinstall
4.x's loader. The loader code in `archinstall/lib/plugins.py` reads
ONLY `importlib.metadata.entry_points().select(group="archinstall
.plugin")`. To make that find us without pip, we write the
`.dist-info/` directory by hand — `importlib.metadata` reads
`entry_points.txt` from any `.dist-info/` it finds on `sys.path`.

### Loader contract (what the module must expose)

archinstall's `load_plugin()` requires three module-level things:

1. **`__archinstall__version__: float`** — checked against the running
   archinstall's MAJOR.MINOR. If the plugin's value is greater, the
   loader errors and refuses to load. The plugin declares `4.0`.
2. **`Plugin` class (capital P)** — `load_plugin()` instantiates it via
   `getattr(module, "Plugin")()`. The instance is stored in
   `archinstall.plugins[<module-name>]`.
3. **Hook methods** on `Plugin` matching archinstall's hook names
   (`on_register`, `on_install`, `on_pacstrap`, etc.). Unknown methods
   are ignored.

## Plugin contract

- `on_register` (also as `on_load`) extends the `Bootloader` enum, which also
  happens at import, before the menu is built.
- `on_add_bootloader(installer)` runs at the start of
  `Installer.add_bootloader()`. It returns `True` when LamBoot was picked, which
  skips archinstall's own step, and `False` otherwise. The hook isn't handed the
  choice, so the plugin reads the arguments from the caller's frame.

### Enum-extension mechanics

Python's `Enum` cannot be subclassed once it has members, so we splice
a new member into the existing class via the documented hack: mint an
instance with `object.__new__(cls)`, set `_name_` / `_value_`, then
insert into `_member_map_`, `_value2member_map_`, `_member_names_`,
and set the class attribute. Verified across CPython 3.11–3.14
(archinstall's Python floor is 3.11).

## Testing

```sh
python3 -m unittest packaging/installers/archinstall/tests/test_plugin_contract.py
tools/ci/package-smoke.sh archinstall
```

The second needs a container engine that can run `--privileged` containers;
rootless Podman will do. It builds `lamboot-bin`, installs into pacstrapped roots with
each supported archinstall, and compares the kernel command line with
archinstall's own for six disk layouts. It doesn't start the installed system.

## Spec reference

The lamboot-install JSON event stream and exit code semantics are
authoritative in `docs/specs/SPEC-LAMBOOT-INSTALLER-PROTOCOL-V1.md` —
amend the plugin in lockstep whenever the spec adds events or codes.

## Upstreaming

archinstall does not currently bundle third-party bootloader plugins —
they live in the user's own plugin path. Submission as a contributed
plugin in the archinstall repository is planned (post-AUR-package shipment).
