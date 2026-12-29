# Maintainer: Nebulosa <nebulosa2007-at-yandex-dot-ru>

pkgname=atch
pkgver=0.7
pkgrel=1
pkgdesc="Lets you attach and detach terminal sessions"
arch=(x86_64)
url="https://github.com/mobydeck/$pkgname"
license=(GPL-3.0-or-later)
depends=(glibc)
makedepends=(
  bash
  lowdown
)
optdepends=('bash-completion: shell completion')
options=(!debug)
source=($url/archive/$pkgver/$pkgname-$pkgver.tar.gz)
b2sums=('43dc7973386822d2399be1da648bf05f037e5053ce2716f576f7d9a21ebf73163acdd36ff0a1566ba260cac4f72db02713af370f98a254fd5352e90b598225e1')

prepare() {
  cd $pkgname-$pkgver
  sed -i 's/pandoc --standalone -t man/lowdown -s -Tman/' makefile
}

build() {
  cd $pkgname-$pkgver
  make STATIC_FLAG= CC="gcc $CFLAGS -I. -Wno-unused-result" LDFLAGS="$LDFLAGS" VERSION="$pkgver"
  make man
}

package() {
  cd $pkgname-$pkgver
  make DESTDIR="$pkgdir" PREFIX=/usr install
}
