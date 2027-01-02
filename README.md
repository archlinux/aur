# aur-logs-gpd

Arch Linux package of [logs-gpd](https://github.com/goabonga/logs-gpd):
terminal viewer following the systemd journal, filtered by level and text,
built on ctui.

It needs [ctui](https://aur.archlinux.org/packages/ctui) >= 0.2.0, an AUR
dependency: install it first, plain makepkg cannot fetch it.

## Installation

```sh
makepkg -si
```

The package builds the tagged source of the upstream repository,
`https://github.com/goabonga/logs-gpd/archive/refs/tags/v<pkgver>.tar.gz`.

## What it installs

| File | Purpose |
| --- | --- |
| `/usr/bin/logs` | the program |
| `/usr/share/man/man1/logs.1` | the manual page |
| `/usr/share/doc/logs-gpd/config.toml` | the example configuration |
| `/usr/share/doc/logs-gpd/README.md` | the upstream readme |
| `/usr/share/licenses/logs-gpd/LICENSE` | the MIT license |

## Update to a new release

Publish the upstream release first. Set `pkgver` (and `pkgrel=1`) to the new
tag `v<pkgver>`, then:

```sh
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

Commit the result as `build: update logs-gpd to <pkgver>`.

## Verification

```sh
scripts/check-sums.sh
makepkg --force       # downloads the tagged source, builds it and runs the upstream tests
```

## Publication

The publish workflow sends the package files to the AUR after a successful CI
run on main, or when manually dispatched. It needs the `AUR_SSH_PRIVATE_KEY`
secret: an AUR key allowed to maintain the `logs-gpd` package.
