# Maintainer: Sylvain POULAIN <sylvain at giscan dot com>
# Maintainer: Justin R. St-Amant <jstamant24 at gmail dot com>
# Contributor: Samuel Mesa <samuelmesa@linuxmail.org>

pkgname=dxflib
pkgver=27.1.0.0
_qcadver=27.1.0.0
pkgrel=1
pkgdesc="Open source C++ library mainly for parsing DXF files"
arch=("x86_64" "i686")
url="https://github.com/qcad/qcad/tree/master/src/3rdparty/dxflib"
license=('GPL2')
makedepends=('qt5-base')
source=("qcad-$_qcadver.tar.gz::https://github.com/qcad/qcad/archive/refs/tags/v$pkgver.tar.gz")
noextract=("qcad-$pkgver.tar.gz")
sha256sums=('a90af23f15abfd77f23a4ccaa313acb222af9cffd9de66de8ec4f5b54f6ae3f0')

prepare() {
  mkdir -p "$srcdir/dxflib"
  bsdtar -xf "$srcdir/qcad-$pkgver.tar.gz" \
      -C "$srcdir/dxflib" --strip-components=4 \
      "qcad-$pkgver/src/3rdparty/dxflib"
}

build() {
  cd "$srcdir/dxflib"
  qmake dxflib.pro
  make
}

package() {
  cd "$srcdir/dxflib"
  install -Dm644 libdxflib.a "$pkgdir/usr/lib/libdxflib.a"
  install -d "$pkgdir/usr/include/dxflib"
  install -m644 src/*.h "$pkgdir/usr/include/dxflib/"
  install -Dm644 gpl-2.0greater.txt "$pkgdir/usr/share/licenses/$pkgname/gpl-2.0greater.txt"
}
