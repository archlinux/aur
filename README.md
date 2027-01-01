# aur-buspirate-gpd

Arch Linux package of [buspirate-gpd](https://github.com/goabonga/buspirate-gpd):
terminal interface for the Bus Pirate v3.6 debugging tool, made of a daemon
that detects the device and holds its serial port and of its client, built
on ctui. It is not affiliated with the maker of the device.

It needs [ctui](https://aur.archlinux.org/packages/ctui) >= 0.2.0, an AUR
dependency: install it first, plain makepkg cannot fetch it.

## Installation

```sh
makepkg -si
sudo systemctl enable --now buspirate-daemon
sudo usermod -aG buspirate-gpd "$USER"      # then log in again
buspirate
```

The package builds the tagged source of the upstream repository,
`https://github.com/goabonga/buspirate-gpd/archive/refs/tags/v<pkgver>.tar.gz`.
The daemon is a system service that runs as its own user, `buspirate-gpd`,
created by the package, without any capability; the unit gives it the group
`uucp`, which owns the serial ports on Arch Linux, and the `ttyUSB` devices
only. The users of the group `buspirate-gpd` reach it through the socket
`/run/buspirate-gpd/buspirate-daemon.sock`. The package does not enable
anything by itself; removing it stops and disables the service.

## Which serial ports the daemon probes

Read this before enabling the service. A Bus Pirate v3.6 has the USB
identifiers of any FT232R adapter (`0403:6001`), so the daemon probes the
serial port of every such adapter that is plugged in: it sends it up to
twenty zero bytes and goes on only when the port answers as a Bus Pirate.
Another device behind such an adapter receives those bytes. To probe one
port only, or to leave some out, write `/etc/buspirate-gpd/daemon.toml`
(the package does not create it) from
`/usr/share/doc/buspirate-gpd/daemon.toml` before starting the service; see
`man buspirate-daemon`.

Taking a Bus Pirate resets its mode: the daemon leaves it in HiZ, the power
supplies and the pull-ups off, when it takes it and when it releases it.

## What it installs

| File | Purpose |
| --- | --- |
| `/usr/bin/buspirate` | the terminal interface |
| `/usr/bin/buspirate-daemon` | the daemon that holds the Bus Pirate and serves it |
| `/usr/lib/systemd/system/buspirate-daemon.service` | system service of the daemon |
| `/usr/lib/sysusers.d/buspirate-gpd.conf` | the user and group `buspirate-gpd` |
| `/usr/share/man/man1/buspirate.1` | the manual page of the interface |
| `/usr/share/man/man8/buspirate-daemon.8` | the manual page of the daemon |
| `/usr/share/doc/buspirate-gpd/README.md` | the upstream readme |
| `/usr/share/doc/buspirate-gpd/config.toml` | every setting of `~/.config/buspirate-gpd/config.toml` with its default |
| `/usr/share/doc/buspirate-gpd/daemon.toml` | the default `/etc/buspirate-gpd/daemon.toml` |
| `/usr/share/licenses/buspirate-gpd/LICENSE` | the MIT license |

## Update to a new release

Publish the upstream release first. Set `pkgver` (and `pkgrel=1`) to the new
tag `v<pkgver>`, then:

```sh
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

Commit the result as `build: update buspirate-gpd to <pkgver>`.

## Verification

```sh
scripts/check-sums.sh
makepkg --force       # downloads the tagged source, builds it and runs the upstream tests
```

## Publication

The publish workflow sends the package files to the AUR after a successful CI
run on main, or when manually dispatched. It needs the `AUR_SSH_PRIVATE_KEY`
secret: an AUR key allowed to maintain the `buspirate-gpd` package.
