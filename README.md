# aur-tasks-gpd

Arch Linux package of [tasks-gpd](https://github.com/goabonga/tasks-gpd):
terminal process viewer that sorts, filters and terminates processes, built
on ctui.

It needs [ctui](https://aur.archlinux.org/packages/ctui) >= 0.2.0, an AUR
dependency: install it first, plain makepkg cannot fetch it.

## Installation

```sh
makepkg -si
```

The package builds the tagged source of the upstream repository,
`https://github.com/goabonga/tasks-gpd/archive/refs/tags/v<pkgver>.tar.gz`.

## What it installs

| File | Purpose |
| --- | --- |
| `/usr/bin/tasks` | the program |
| `/usr/share/man/man1/tasks.1` | the manual page |
| `/usr/share/doc/tasks-gpd/README.md` | the upstream readme |
| `/usr/share/doc/tasks-gpd/config.toml` | the example configuration |
| `/usr/share/licenses/tasks-gpd/LICENSE` | the MIT license |

## Optional dependencies

| Package | Purpose |
| --- | --- |
| `sudo` | terminate the processes of other users with your own password |
| `ttf-nerd-fonts-symbols` | glyphs of the interface, replaced by `--ascii` |

## Update to a new release

Publish the upstream release first. Set `pkgver` (and `pkgrel=1`) to the new
tag `v<pkgver>`, then:

```sh
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

Commit the result as `build: update tasks-gpd to <pkgver>`.

## Verification

```sh
scripts/check-sums.sh
makepkg --force       # downloads the tagged source, builds it and runs the upstream tests
```

## Publication

The publish workflow sends the package files to the AUR after a successful CI
run on main, or when manually dispatched. It needs the `AUR_SSH_PRIVATE_KEY`
secret: an AUR key allowed to maintain the `tasks-gpd` package.
