# Maintainer: Tércio Martins <echo dGVyY2lvd2VuZGVsQGdtYWlsLmNvbQo= | base64 -d>

pkgname=sdl3trs
pkgver=1.2.36
_commit=fa5730feca2afbb3cf8b86243bcc6d049f73f7e6
_pkgname="sdltrs-$_commit-$_commit"
pkgrel=1
arch=('x86_64')
pkgdesc="TRS-80 Model I/III/4/4P emulator (SDL3 version, with hardware rendering)"
url="https://gitlab.com/jengun/sdltrs"
license=('BSD-2-Clause')
depends=('hicolor-icon-theme' 'sdl3')
makedepends=('cmake')
source=("$pkgname-$pkgver.tar.gz::https://gitlab.com/api/v4/projects/jengun%2Fsdltrs/repository/archive?sha=${_commit}")
b2sums=('SKIP')

build() {
  cmake $_pkgname \
        -Bbuild \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build/
}

package() {
  cd build
  make DESTDIR="$pkgdir" install

  install -dm755 "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 "$srcdir/$_pkgname/LICENSE" \
          -t "$pkgdir/usr/share/licenses/$pkgname"
}
