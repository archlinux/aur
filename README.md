# aur-pass-gpd

Arch Linux package of [pass-gpd](https://github.com/goabonga/pass-gpd):
terminal password and OTP manager compatible with the pass password store,
built on ctui.

It needs [ctui](https://aur.archlinux.org/packages/ctui) >= 0.2.0, an AUR
dependency: install it first, plain makepkg cannot fetch it.

## Installation

```sh
makepkg -si
```

The package builds the tagged source of the upstream repository,
`https://github.com/goabonga/pass-gpd/archive/refs/tags/v<pkgver>.tar.gz`.

## What it installs

| File | Purpose |
| --- | --- |
| `/usr/bin/pass-gpd` | the program |
| `/usr/share/man/man1/pass-gpd.1` | the manual page |
| `/usr/share/doc/pass-gpd/README.md` | the upstream readme |
| `/usr/share/licenses/pass-gpd/LICENSE` | the MIT license |

## Update to a new release

Publish the upstream release first. Set `pkgver` (and `pkgrel=1`) to the new
tag `v<pkgver>`, then:

```sh
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

Commit the result as `build: update pass-gpd to <pkgver>`.

## First release

This repository is prepared before the first upstream release: `pkgver` is
`0.1.0` and `sha256sums` is `SKIP`. Once `v0.1.0` is published on GitHub,
follow the update steps above (updpkgsums replaces `SKIP` with the real
checksum), check that `makepkg --force` builds and tests it, then push this
repository to `git@github.com:goabonga/aur-pass-gpd.git`.

## Verification

```sh
scripts/check-sums.sh
makepkg --force       # downloads the tagged source, builds it and runs the upstream tests
```

## Publication

The publish workflow sends the package files to the AUR after a successful CI
run on main, or when manually dispatched. It needs the `AUR_SSH_PRIVATE_KEY`
secret: an AUR key allowed to maintain the `pass-gpd` package.
