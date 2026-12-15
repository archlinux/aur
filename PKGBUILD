# Maintainer: Sylvain POULAIN <sylvain at giscan dot com>
# Maintainer: Justin R. St-Amant <jstamant24 at gmail dot com>
# Contributor: Samuel Mesa <samuelmesa@linuxmail.org>

pkgname=dxflib
pkgver=27.1.0.0
pkgrel=2
pkgdesc="Open source C++ library mainly for parsing DXF files (shared library)"
arch=("x86_64" "i686")
url="https://github.com/qcad/qcad/tree/master/src/3rdparty/dxflib"
license=('GPL2')
depends=('gcc-libs')
makedepends=('qt5-base')
source=("qcad-$pkgver.tar.gz::https://github.com/qcad/qcad/archive/refs/tags/v$pkgver.tar.gz")
noextract=("qcad-$pkgver.tar.gz")
sha256sums=('a90af23f15abfd77f23a4ccaa313acb222af9cffd9de66de8ec4f5b54f6ae3f0')

prepare() {
  mkdir -p "$srcdir/dxflib"
  bsdtar -xf "$srcdir/qcad-$pkgver.tar.gz" \
      -C "$srcdir/dxflib" --strip-components=4 \
      "qcad-$pkgver/src/3rdparty/dxflib"

  cd "$srcdir/dxflib"
  sed -i 's/CONFIG += staticlib/CONFIG += shared/' dxflib.pro
  echo "VERSION = $pkgver" >> dxflib.pro
}

build() {
  cd "$srcdir/dxflib"
  qmake dxflib.pro
  make
}

package() {
  cd "$srcdir/dxflib"
  install -d "$pkgdir/usr/lib" "$pkgdir/usr/include/dxflib"
  cp -a libdxflib.so* "$pkgdir/usr/lib/"
  install -m644 src/*.h "$pkgdir/usr/include/dxflib/"
  install -Dm644 gpl-2.0greater.txt "$pkgdir/usr/share/licenses/$pkgname/gpl-2.0greater.txt"
}
