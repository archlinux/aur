# aur-files-gpd

Arch Linux package of [files-gpd](https://github.com/goabonga/files-gpd):
terminal file manager built on ctui.

It needs [ctui](https://aur.archlinux.org/packages/ctui) >= 0.2.0, an AUR
dependency: install it first, plain makepkg cannot fetch it.

## Installation

```sh
makepkg -si
```

The package builds the tagged source of the upstream repository,
`https://github.com/goabonga/files-gpd/archive/refs/tags/v<pkgver>.tar.gz`.

## What it installs

| File | Purpose |
| --- | --- |
| `/usr/bin/files` | the program |
| `/usr/share/man/man1/files.1` | the manual page |
| `/usr/share/files/` | the language definitions of the highlighting |
| `/usr/share/doc/files-gpd/README.md` | the upstream readme |
| `/usr/share/licenses/files-gpd/LICENSE` | the MIT license |

## Update to a new release

Publish the upstream release first. Set `pkgver` (and `pkgrel=1`) to the new
tag `v<pkgver>`, then:

```sh
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

Commit the result as `build: update files-gpd to <pkgver>`.

## First release

This repository is prepared before the first upstream release: `pkgver` is
`0.1.0` and `sha256sums` is `SKIP`. Once `v0.1.0` is published on GitHub,
follow the update steps above (updpkgsums replaces `SKIP` with the real
checksum), check that `makepkg --force` builds and tests it, then push this
repository to `git@github.com:goabonga/aur-files-gpd.git`.

## Verification

```sh
scripts/check-sums.sh
makepkg --force       # downloads the tagged source, builds it and runs the upstream tests
```

## Publication

The publish workflow sends the package files to the AUR after a successful CI
run on main, or when manually dispatched. It needs the `AUR_SSH_PRIVATE_KEY`
secret: an AUR key allowed to maintain the `files-gpd` package.
