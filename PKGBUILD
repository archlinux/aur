pkgname=openxlsx
pkgver=0.5.3
pkgrel=1
pkgdesc="A C++ library for reading, writing, creating and modifying Microsoft Excel (.xlsx) files"
arch=('x86_64')
url="https://github.com/troldal/OpenXLSX"
license=('BSD-3-Clause')
depends=(glibc libstdc++ libgcc libzip pugixml)
makedepends=('cmake')
source=("https://codeberg.org/lars_uffmann/OpenXLSX/archive/v${pkgver}.tar.gz")
sha256sums=('6ce19123c66e47b7000386e5d8c4db877c6a6556f31596c496a99311ae42b5ef')

prepare() {
  cd "${srcdir}/openxlsx"
}

build() {
  cd "${srcdir}/openxlsx"
  cmake -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_UNITY_BUILD=OFF \
    -DBUILD_SHARED_LIBS=ON \
    -DOPENXLSX_ENABLE_LIBZIP=ON \
    -DOPENXLSX_BUILD_SAMPLES=OFF \
    -DOPENXLSX_CREATE_DOCS=OFF \
    -DUSE_SYSTEM_LIBS=ON \
    -DOPENXLSX_INSTALL_SAMPLE_SOURCES=OFF \
    -DOPENXLSX_LOCAL_PACKAGES_ONLY=ON -B build .
  cmake --build build
}

package() {
  cd "$srcdir/openxlsx"
  DESTDIR="$pkgdir" cmake --build build --target install
}
