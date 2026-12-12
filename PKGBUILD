# Maintainer: Lehel Gyuro <lehel@freemail.hu>

pkgname=libindi-orion-ssg3
pkgver=2.2.6.1
pkgrel=1
pkgdesc="INDI driver for products manufactured by indi-orion-ssg3"
url="http://www.indilib.org/index.php?title=Main_Page"
license=(LGPL-2.1-or-later)
arch=(i686 x86_64 aarch64)
depends=(libindi=${pkgver})
makedepends=(cmake)
source=("https://github.com/indilib/indi-3rdparty/archive/v${pkgver}.tar.gz")
sha256sums=("3576a773f50dfc22ac1392d64ac4c3e70641eecbc9895784fd738a4b104291df")

prepare() {
  mkdir -p build
  cd indi-3rdparty-${pkgver}
  sed -i -e 's@"/lib@"/usr/lib@' indi-orion-ssg3/CMakeLists.txt
}

build() {
  cd build
  cmake -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DUDEVRULES_INSTALL_DIR=/usr/lib/udev/rules.d \
    -DRULES_INSTALL_DIR=/usr/lib/udev/rules.d \
    -DFIRMWARE_INSTALL_DIR=/usr \
    ../indi-3rdparty-${pkgver}/indi-orion-ssg3/
  make
}

package() {
  cd build
  make DESTDIR="$pkgdir" install
}
