# Maintainer: Nebulosa <nebulosa2007-at-yandex-dot-ru>

pkgname=atch
pkgver=0.7.1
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
b2sums=('9ca3e14fd1ad5f9e3941c013379decd19fae17401e117d594ca8fd3d0ca2007c78234b3362d71185a268b176ff5bcd6797bd716ad909a4a7c5fdd55fb5de3631')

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
