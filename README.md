# aur-monitor-gpd

Arch Linux package of [monitor-gpd](https://github.com/goabonga/monitor-gpd):
terminal dashboard of the processor, memory, network, disks, sensors,
graphics cards and batteries of a Linux machine, built on ctui.

It needs [ctui](https://aur.archlinux.org/packages/ctui) >= 0.2.0, an AUR
dependency: install it first, plain makepkg cannot fetch it.

The optional dependencies `logs-gpd`, `network-gpd` and `tasks-gpd` are the
programs the dashboard opens, and `ttf-nerd-fonts-symbols` provides the icons
of the interface.

## Installation

```sh
makepkg -si
```

The package builds the tagged source of the upstream repository,
`https://github.com/goabonga/monitor-gpd/archive/refs/tags/v<pkgver>.tar.gz`.

## What it installs

| File | Purpose |
| --- | --- |
| `/usr/bin/monitor` | the program |
| `/usr/share/man/man1/monitor.1` | the manual page |
| `/usr/share/doc/monitor-gpd/README.md` | the upstream readme |
| `/usr/share/doc/monitor-gpd/examples/config.toml` | the example configuration |
| `/usr/share/licenses/monitor-gpd/LICENSE` | the MIT license |

## Update to a new release

Publish the upstream release first. Set `pkgver` (and `pkgrel=1`) to the new
tag `v<pkgver>`, then:

```sh
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

Commit the result as `build: update monitor-gpd to <pkgver>`.

## Verification

```sh
scripts/check-sums.sh
makepkg --force       # downloads the tagged source, builds it and runs the upstream tests
```

## Publication

The publish workflow sends the package files to the AUR after a successful CI
run on main, or when manually dispatched. It needs the `AUR_SSH_PRIVATE_KEY`
secret: an AUR key allowed to maintain the `monitor-gpd` package.
