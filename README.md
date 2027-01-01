# aur-sdr-gpd

Arch Linux package of [sdr-gpd](https://github.com/goabonga/sdr-gpd):
a terminal receiver for the RTL-SDR dongles and the bladeRF boards, made of a
daemon that detects them, tunes them and captures their samples, and of its
client, built on ctui. It only receives.

It needs [ctui](https://aur.archlinux.org/packages/ctui) >= 0.2.0, an AUR
dependency: install it first, plain makepkg cannot fetch it.

## Installation

```sh
makepkg -si
sudo systemctl enable --now sdr-daemon
sudo usermod -aG sdr-gpd "$USER"      # then log in again
sdr
```

The package builds the tagged source of the upstream repository,
`https://github.com/goabonga/sdr-gpd/archive/refs/tags/v<pkgver>.tar.gz`.

The daemon is a system service that runs as its own user, `sdr-gpd`, created
by the package, without any privilege. It opens the RTL-SDR dongles as a
member of the group `rtlsdr`, to which the rules of the `rtl-sdr` package
give them, and the bladeRF boards through the rules of this package, which
give them to the group `sdr-gpd`: the rules of the `bladerf` package give
them to the user logged in at the machine alone. A receiver that was plugged
in before the installation must be unplugged and plugged in again. The users
of the group `sdr-gpd` reach the daemon through the socket
`/run/sdr-gpd/sdr-daemon.sock` and read its captures in
`/var/lib/sdr-gpd/captures`, which the package never removes. The package
does not enable anything by itself; removing it stops and disables the
service.

## What it installs

| File | Purpose |
| --- | --- |
| `/usr/bin/sdr` | the terminal interface |
| `/usr/bin/sdr-daemon` | the daemon that receives from the radios and serves them |
| `/usr/lib/systemd/system/sdr-daemon.service` | system service of the daemon |
| `/usr/lib/sysusers.d/sdr-gpd.conf` | the user and group `sdr-gpd` |
| `/usr/lib/udev/rules.d/71-sdr-gpd.rules` | the bladeRF boards for the group `sdr-gpd` |
| `/usr/share/man/man1/sdr.1` | the manual page of the interface |
| `/usr/share/man/man8/sdr-daemon.8` | the manual page of the daemon |
| `/usr/share/doc/sdr-gpd/README.md` | the upstream readme |
| `/usr/share/doc/sdr-gpd/config.toml` | every setting of `~/.config/sdr-gpd/config.toml` with its default |
| `/usr/share/licenses/sdr-gpd/LICENSE` | the MIT license |

## Update to a new release

Publish the upstream release first. Set `pkgver` (and `pkgrel=1`) to the new
tag `v<pkgver>`, then:

```sh
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

Commit the result as `build: update sdr-gpd to <pkgver>`.

## Verification

```sh
scripts/check-sums.sh
makepkg --force       # downloads the tagged source, builds it and runs the upstream tests
```

## Publication

The publish workflow sends the package files to the AUR after a successful CI
run on main, or when manually dispatched. It needs the `AUR_SSH_PRIVATE_KEY`
secret: an AUR key allowed to maintain the `sdr-gpd` package.
