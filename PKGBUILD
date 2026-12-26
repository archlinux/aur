# shellcheck shell=bash
# -*- sh -*-

#  Maintainer: Klaus Alexander Seiﬆrup <$(echo 0x1fd+d59decfa=40 | tr 0-9+a-f=x ka-i@p-u.l)>
# Contributor: éclairevoyant

_pkgname='nimdow'
pkgname="$_pkgname-git"
pkgdesc='Tiling window manager written in Nim (development version)'
pkgver=0.7.41.r2.gf81fd9c
pkgrel=1
url='https://github.com/avahe-kellenberger/nimdow'
arch=('x86_64')
license=('GPL-2.0-or-later')
makedepends=('git' 'nim')
depends=('glibc')
provides=('nimdow')
conflicts=("${provides[@]}")
source=("git+$url.git")
sha256sums=('SKIP')

_setup() {
  _nimble_dir="$srcdir/nimbleDir"
  _path="$_nimble_dir/bin:$PATH"

  cd "$_pkgname"
}

pkgver() {
  _setup

  git describe --long --tags \
    | sed 's/^v//;s/-rc\d*//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  _setup

  export CHOOSENIM_NO_ANALYTICS=1

  PATH="$_path" nimble refresh -l
  PATH="$_path" nimble install -d -l
}

build() {
  _setup

  PATH="$_path" nimble install -l --verbose \
    --deepcopy:on \
    --passNim:--passC:"\"$CFLAGS\"" --passNim:--passL:"\"$LDFLAGS\""
}

package() {
  _setup

  install -Dm0755 -t "$pkgdir/usr/bin/" \
    nimdow
  install -Dm0644 -t "$pkgdir/usr/share/man/man1/" \
    doc/nimdow.1
  install -Dm0644 -t "$pkgdir/usr/share/nimdow" \
    config.default.toml
  install -Dm0644 -t "$pkgdir/usr/share/xsessions" \
    nimdow.desktop
  install -Dm0644 -t "$pkgdir/usr/share/doc/$pkgname/" \
    README.md

  cd "$pkgdir/usr/share/doc" && ln -sr "$pkgname" "$_pkgname"
}

# eof
