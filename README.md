# aur-gps-gpd

Arch Linux package of [gps-gpd](https://github.com/goabonga/gps-gpd):
terminal display of the position a GPS receiver gives, on a world map and
in figures, made of a daemon that finds the receiver among the serial
devices and of its client, built on ctui.

It needs [ctui](https://aur.archlinux.org/packages/ctui) >= 0.2.0, an AUR
dependency: install it first, plain makepkg cannot fetch it.

It conflicts with `gpsd`, which also installs the manual page `gps(1)`: pacman
removes one to install the other.

## Installation

```sh
makepkg -si
sudo systemctl enable --now gps-daemon
sudo usermod -aG gps-gpd "$USER"      # then log in again
gps
```

The package builds the tagged source of the upstream repository,
`https://github.com/goabonga/gps-gpd/archive/refs/tags/v<pkgver>.tar.gz`.
The daemon is a system service that runs as its own user, `gps-gpd`,
created by the package as a member of the group `uucp`, which owns the
serial devices on Arch Linux; it has no capability. It looks for the
receiver among `/dev/ttyUSB*` and `/dev/ttyACM*` and listens to each of
them in turn: `gps-daemon(8)` says how to name the device instead. The
users of the group `gps-gpd` reach it through the socket
`/run/gps-gpd/gps-daemon.sock`. The package does not enable anything by
itself; removing it stops and disables the service.

## What it installs

| File | Purpose |
| --- | --- |
| `/usr/bin/gps` | the terminal interface |
| `/usr/bin/gps-daemon` | the daemon that reads the receiver and serves its fix |
| `/usr/lib/systemd/system/gps-daemon.service` | system service of the daemon |
| `/usr/lib/sysusers.d/gps-gpd.conf` | the user and group `gps-gpd` |
| `/usr/share/man/man1/gps.1` | the manual page of the interface |
| `/usr/share/man/man8/gps-daemon.8` | the manual page of the daemon |
| `/usr/share/doc/gps-gpd/README.md` | the upstream readme |
| `/usr/share/doc/gps-gpd/config.toml` | every setting of `~/.config/gps-gpd/config.toml` with its default |
| `/usr/share/licenses/gps-gpd/LICENSE` | the MIT license |

## Update to a new release

Publish the upstream release first. Set `pkgver` (and `pkgrel=1`) to the new
tag `v<pkgver>`, then:

```sh
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

Commit the result as `build: update gps-gpd to <pkgver>`.

## Verification

```sh
scripts/check-sums.sh
makepkg --force       # downloads the tagged source, builds it and runs the upstream tests
```

## Publication

The publish workflow sends the package files to the AUR after a successful CI
run on main, or when manually dispatched. It needs the `AUR_SSH_PRIVATE_KEY`
secret: an AUR key allowed to maintain the `gps-gpd` package.
