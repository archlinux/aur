# aur-session-gpd

Arch Linux package of [session-gpd](https://github.com/goabonga/session-gpd):
a kiosk terminal session, cage running foot and tmux.

## Installation

```sh
makepkg -si
```

The package builds the tagged source of the upstream repository,
`https://github.com/goabonga/session-gpd/archive/refs/tags/v<pkgver>.tar.gz`.

The session is not started by the package: the upstream readme and
`man session-gpd` give the lines to add to the login shell.

## What it installs

| File | Purpose |
| --- | --- |
| `/usr/bin/session-gpd` | the launcher of the session |
| `/usr/bin/tmux-ssh` | ssh in place of the tmux client |
| `/usr/lib/session-gpd/` | the helpers the session runs |
| `/usr/share/session-gpd/foot.ini` | the configuration of the terminal |
| `/usr/share/session-gpd/tmux.conf` | the configuration of tmux |
| `/usr/share/session-gpd/examples/` | a keyd configuration and a user tmux file to copy |
| `/etc/session-gpd.conf` | the screen rotation, commented out; kept on update |
| `/usr/share/man/man1/session-gpd.1` | the manual page |
| `/usr/share/doc/session-gpd/README.md` | the upstream readme |
| `/usr/share/licenses/session-gpd/LICENSE` | the MIT license |

## Optional dependencies

The menus of the session use `keyd`, `iwd`, `openvpn`,
[bluetooth-gpd](https://github.com/goabonga/bluetooth-gpd) and
[mixer-gpd](https://github.com/goabonga/mixer-gpd) when they are installed;
an item whose program is missing is disabled. The packaged terminal
configuration names the font of `ttf-meslo-nerd`.

## Update to a new release

Publish the upstream release first. Set `pkgver` (and `pkgrel=1`) to the new
tag `v<pkgver>`, then:

```sh
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

Commit the result as `build: update session-gpd to <pkgver>`.

## First release

This repository is prepared before the first upstream release: `pkgver` is
`0.1.0` and `sha256sums` is `SKIP`. Once `v0.1.0` is published on GitHub,
follow the update steps above (updpkgsums replaces `SKIP` with the real
checksum), check that `makepkg --force` builds and tests it, then push this
repository to `git@github.com:goabonga/aur-session-gpd.git`.

## Verification

```sh
scripts/check-sums.sh
makepkg --force       # downloads the tagged source and runs the upstream tests
```

## Publication

The publish workflow sends the package files to the AUR after a successful CI
run on main, or when manually dispatched. It needs the `AUR_SSH_PRIVATE_KEY`
secret: an AUR key allowed to maintain the `session-gpd` package.
