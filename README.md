# ELAN3125 native touch fingerprint support for Linux

**Version 0.5.0-beta — experimental, not security-certified.**

This project adapts the ELAN SPI driver and SIGFM matcher for native press/touch
capture on the ASUS VivoBook S14 S435EA. It is not an official libfprint release.
The Arch Linux package is a side-by-side installation, not a replacement for the
system libfprint package. Installation alone does not activate the experimental
library, alter PAM, overwrite biometric templates, or restart fprintd.

## Tested configuration

| Item | Value |
| --- | --- |
| Laptop | ASUS VivoBook S14 S435EA |
| ACPI ID | ELAN70A1 |
| Associated HID ID | 04F3:3125 |
| Fingerprint IC | ELAN eFSA80SC (sensor ID 14) |
| Interface | SPI, with HID side channel |
| Capture | Native 80 x 80 pixels, press/touch |
| Driver ID | elanspi-touch |
| Matcher | SIGFM with corrected point comparator |
| Enrollment | 20 driver stages (fprintd reported 21 total stages) |
| Match threshold | 100 (score, not a percentage) |
| SPI buffer | 32768 bytes |
| Userspace | Arch Linux x86_64, OpenCV 5.1.0, libfprint SIGFM fork 1.94.5 |

Only this hardware configuration has been tested. The HID identifier belongs to
the associated HID device, not necessarily a USB fingerprint reader. Do not use
this package on a system with additional fingerprint readers: while active,
fprintd loads the private build with only the ELAN driver enabled.

Functional testing of earlier revisions included enrollment, verification,
restart, suspend/resume and cancellation. The v0.5 matcher was tested with an
existing enrolled finger: some genuine attempts were rejected; no false accepts
were reported in the limited informal tests. These observations do not establish
an independently measured false-acceptance rate, resistance to spoofing, or
security equivalence with Windows Hello. The old fork also lacks newer upstream
libfprint changes. Keep password authentication and do not deploy for privileged
or production authentication without further review. No PAM changes are automatically applied.

## 1. Check hardware

Run as your regular user:

```sh
ls /sys/bus/acpi/devices/ELAN70A1:* /sys/bus/hid/devices/*:04F3:3125.*
ls /sys/bus/spi/devices/*ELAN70A1* /dev/spidev*
cat /sys/module/spidev/parameters/bufsiz
```

The stock libfprint udev rule should bind the SPI device to spidev. Verify with:

```sh
grep -n ELAN70A1 /usr/lib/udev/rules.d/70-libfprint-2.rules
```

This package deliberately does not install competing udev rules or make spidev
world-readable. If the stock rule is missing, stop and investigate before
proceeding. On the tested machine the existing stock rule was sufficient.

## 2. Build and install (Arch Linux)

Use a fully updated system. Clone the public repository and check out the release tag. From the directory containing PKGBUILD:

```sh
sudo pacman -Syu --needed base-devel
makepkg --verifysource
makepkg -si
```

Review the PKGBUILD before building. Run makepkg as a non-root user. The build
runs SIGFM unit tests and Meson tests. Some driver tests are expected to be
skipped because the build enables only elanspi and disables introspection.
The release source snapshot is downloaded with a SHA-256 checksum and cross-checked against the patch.
It is already patched; the recipe does not apply the patch a second time.

The private library is installed in `/opt/libfprint-elan3125-sigfm/lib`.
Configuration examples are in `/usr/share/libfprint-elan3125-sigfm/`.
The official libfprint and fprintd packages remain installed. No files in
`/usr/lib/libfprint-2.so*` are replaced.

Before activation, check dynamic linkage:

```sh
LD_LIBRARY_PATH=/opt/libfprint-elan3125-sigfm/lib ldd -r /usr/lib/fprintd 2>&1 | grep -E 'libfprint|undefined symbol|not found'
```

The private library must be selected and there must be no missing dependencies
or undefined symbols. A successful link check alone does not establish full ABI
compatibility. Rebuild and retest after changes to OpenCV or fprintd.

## 3. Activate explicitly

If fprintd was started manually in a terminal, stop that instance with Ctrl+C.
Keep a password-authenticated session available. Check existing overrides:

```sh
systemctl cat fprintd.service
```

If migrating from the previous manual installation, first back up the existing
`/etc/systemd/system/fprintd.service.d/elan.conf` (if present):

```sh
sudo install -d -m 700 /root/elan3125-backups
sudo cp -a /etc/systemd/system/fprintd.service.d/elan.conf /root/elan3125-backups/elan.conf.$(date +%Y%m%d-%H%M%S)
```

Skip the copy on a new installation with no such file. Check other drop-ins for
conflicting LD_LIBRARY_PATH settings. Back up existing templates, if any, in a
root-only directory (optional but recommended when migrating):

```sh
sudo cp -a /var/lib/fprint/"$USER"/elanspi-touch /root/elan3125-backups/templates.$(date +%Y%m%d-%H%M%S)
```

Do not share these backups. On a new installation, omit the template copy if
the source directory does not exist.

Check `cat /sys/module/spidev/parameters/bufsiz`. If already 32768, keep the
existing persistent module configuration. If not configured, review existing
spidev options in `/etc/modprobe.d` and `/usr/lib/modprobe.d`, back up any file
with the same name and install the provided example:

```sh
sudo install -Dm644 /usr/share/libfprint-elan3125-sigfm/elan-fingerprint.conf /etc/modprobe.d/elan-fingerprint.conf
```

The module option affects all spidev devices. Reboot to apply it rather than
unloading a potentially in-use module. If an initramfs loads spidev early, its
configuration may also need to be updated using your distribution's normal
initramfs procedure (on Arch with dracut, review your dracut setup first).

Enable the private library by installing the example drop-in:

```sh
sudo systemctl stop fprintd.service
sudo install -Dm644 /usr/share/libfprint-elan3125-sigfm/elan.conf /etc/systemd/system/fprintd.service.d/elan.conf
sudo systemctl daemon-reload && sudo systemctl restart fprintd.service
```

Confirm the library actually loaded (fprintd is D-Bus activated and may exit
when idle, so run during a verification if needed):

```sh
sudo grep -m1 '/opt/libfprint-elan3125-sigfm/lib/libfprint-2.so' /proc/$(pgrep -xo fprintd)/maps
```

## 4. Test

On migration, verify the existing template before re-enrolling:

```sh
fprintd-list "$USER"
fprintd-verify -f left-index-finger
```

If no template exists, enroll a finger using its actual name:

```sh
fprintd-enroll -f left-index-finger
```

Keep the sensor clear during calibration. Lift the finger completely between
captures and vary position and angle gradually. Test genuine and other fingers
separately, cancel a verification, then test again. Retest after a reboot and
a suspend/resume. Do not work around the thermal protection. If verification
accepts any unregistered finger, stop using the experimental driver.

KDE Plasma's native screen locker was tested successfully on the S435EA, including
password fallback. Wake the lock screen with the mouse or keyboard if necessary
before touching the sensor. No PAM modification is required on the tested Arch
installation. Check the existing `kde-fingerprint` PAM service first.

Plasma Login Manager (not SDDM) was also tested with a local, opt-in PAM
workaround. See [PLASMA-LOGIN.md](PLASMA-LOGIN.md) for limitations and rollback.
Password and fingerprint login worked, and password fallback worked after the
biometric attempt ended. The workaround is not native parallel authentication.
Keep password-only authentication for sudo and polkit. No PAM modification is
performed by this package.

## 5. Rollback and uninstall

If you installed the optional Plasma Login Manager PAM override, restore the
original password configuration first (see PLASMA-LOGIN.md).

Stop fprintd and remove only the override installed for this package, after
checking it has the expected contents:

```sh
cat /etc/systemd/system/fprintd.service.d/elan.conf
sudo systemctl stop fprintd.service
sudo rm /etc/systemd/system/fprintd.service.d/elan.conf
```

If you migrated from a previous manual version, restore the specific backup of
`elan.conf` created above instead of leaving it absent. Otherwise the stock
system library will be used. Do not remove unrelated overrides. Then:

```sh
sudo systemctl daemon-reload && sudo systemctl restart fprintd.service
sudo pacman -R libfprint-elan3125-sigfm
```

If this package's setup was the only reason for the added module option, remove
or restore `/etc/modprobe.d/elan-fingerprint.conf` as appropriate and reboot.
Do not remove it when rolling back to a previous ELAN driver that also needs it.
Existing biometric templates are left untouched. If you want to delete them,
use fprintd-delete while the corresponding driver is active. The package does
not delete previous manual `/opt/libfprint-elan*` installations.

## Troubleshooting

```sh
systemctl cat fprintd.service
journalctl -b -u fprintd.service --no-pager
cat /sys/module/spidev/parameters/bufsiz
```

For debug output, stop the system daemon, run the private daemon in the
foreground, then test from a second terminal:

```sh
sudo systemctl stop fprintd.service
sudo env LD_LIBRARY_PATH=/opt/libfprint-elan3125-sigfm/lib G_MESSAGES_DEBUG=all /usr/lib/fprintd -t
```

Stop it with Ctrl+C and restart the service. Redact personal identifiers and
sensitive data before sharing logs. Never upload `/var/lib/fprint` or raw
fingerprint images from your own sensor.

## Source and credits

- libfprint: https://gitlab.freedesktop.org/libfprint/libfprint
- SIGFM fork: https://github.com/goodix-fp-linux-dev/libfprint
- Base commit used by the development worktree:
  `07306bbc9256942595e31fb0f407b364ffa24d07` (libfprint 1.94.5).
- ELAN SPI reverse engineering and original driver: https://github.com/mincrmatt12/elan-spi-fingerprint
- ELAN SPI/SIGFM adaptations: https://github.com/r4nd3l/elan-3104-fingerprint-linux
- Capture race fix and integration work: https://github.com/kavindamihiran/asus-x513-fingerprint-linux (LGPL-2.1; see its license). See original source headers and AUTHORS.
- S435EA adaptations: HID matching, native touch, enrollment stage count,
  OpenCV 5 build, memory and serialization fixes, exact template comparison,
  hardware restriction, and comparator correction.

The source snapshot is supplied as a release asset; the cumulative patch is tracked in this repository. The original
COPYING and copyright notices are retained. libfprint and SIGFM are licensed
under LGPL-2.1-or-later; individual bundled components retain their notices.
See the source archive for full license terms. Original source headers, AUTHORS and COPYING must be retained.
