# aur-nfc-gpd

Arch Linux package of [nfc-gpd](https://github.com/goabonga/nfc-gpd):
terminal view of the NFC readers and of the tags put on them, made of a
daemon that finds the readers through PC/SC and reads the tags, and of its
client, built on ctui. It only reads what a tag gives openly.

It needs [ctui](https://aur.archlinux.org/packages/ctui) >= 0.2.0, an AUR
dependency: install it first, plain makepkg cannot fetch it.

It conflicts with `tlp`, which also installs `/usr/bin/nfc` and its manual
page: pacman removes one to install the other.

## Installation

```sh
makepkg -si
sudo pacman -S --needed ccid              # or acsccid, for the readers of ACS
sudo systemctl enable --now nfc-daemon
sudo usermod -aG nfc-gpd "$USER"          # then log in again
nfc
```

The package builds the tagged source of the upstream repository,
`https://github.com/goabonga/nfc-gpd/archive/refs/tags/v<pkgver>.tar.gz`.
The daemon is a system service that runs as its own user, `nfc-gpd`, created
by the package, without any privilege. It reaches the readers through
`pcscd`, of the `pcsclite` package: its unit asks for `pcscd.socket`, so
enabling the service is what makes `pcscd` run. `pcscd` needs a driver for
the reader, which is an optional dependency: `ccid`, or `acsccid` for the
readers of ACS such as the ACR122U. The users of the group `nfc-gpd` reach
the daemon through the socket `/run/nfc-gpd/nfc-daemon.sock`, and so read
every tag put on a reader. The package does not enable anything by itself;
removing it stops and disables the service.

## What it installs

| File | Purpose |
| --- | --- |
| `/usr/bin/nfc` | the terminal interface |
| `/usr/bin/nfc-daemon` | the daemon that finds the readers and reads the tags |
| `/usr/lib/systemd/system/nfc-daemon.service` | system service of the daemon |
| `/usr/lib/sysusers.d/nfc-gpd.conf` | the user and group `nfc-gpd` |
| `/usr/share/polkit-1/rules.d/nfc-gpd.rules` | lets the user `nfc-gpd` use `pcscd` |
| `/usr/share/man/man1/nfc.1` | the manual page of the interface |
| `/usr/share/man/man8/nfc-daemon.8` | the manual page of the daemon |
| `/usr/share/doc/nfc-gpd/README.md` | the upstream readme |
| `/usr/share/doc/nfc-gpd/config.toml` | every setting of `~/.config/nfc-gpd/config.toml` with its default |
| `/usr/share/licenses/nfc-gpd/LICENSE` | the MIT license |

## The polkit rule

`pcscd` asks polkit who may use the readers, and by default only lets the
users of an active local session. A system service has no session, so the
package installs a rule that answers yes to the user `nfc-gpd`, and to
nobody else, for the two actions of `pcscd`
(`org.debian.pcsc-lite.access_pcsc` and `org.debian.pcsc-lite.access_card`).

## A reader held by the kernel

The kernel has its own drivers for some NFC chips: `pn533_usb` takes the
readers built on a PN533, the ACR122U among them, before `pcscd` can open
them, and the reader stays unseen. The package never blacklists a module:
`nfc-daemon(8)` describes what to do.

## Update to a new release

Publish the upstream release first. Set `pkgver` (and `pkgrel=1`) to the new
tag `v<pkgver>`, then:

```sh
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

Commit the result as `build: update nfc-gpd to <pkgver>`.

## Verification

```sh
scripts/check-sums.sh
makepkg --force       # downloads the tagged source, builds it and runs the upstream tests
```

## Publication

The publish workflow sends the package files to the AUR after a successful CI
run on main, or when manually dispatched. It needs the `AUR_SSH_PRIVATE_KEY`
secret: an AUR key allowed to maintain the `nfc-gpd` package.
