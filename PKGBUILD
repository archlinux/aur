# Maintainer: Nebulosa <nebulosa2007-at-yandex-dot-ru>

pkgname=atch
pkgver=0.6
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
options=(!debug)
source=($url/archive/$pkgver/$pkgname-$pkgver.tar.gz)
b2sums=('91fd05ddab3ec5089f980a784b1b152cf4e45e98ca88dab524c6ab9f6589b3d08a24991f13a14b0b30d48103eba0ccf31705971ddee0e873ab54b7213f1151df')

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
  install -vDm 755 $pkgname -t "$pkgdir"/usr/bin/
  install -vDm 644 atch.1   -t "$pkgdir"/usr/share/man/man1/
}
