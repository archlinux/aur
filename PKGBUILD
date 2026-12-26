pkgname=mingw-w64-openxlsx
pkgver=0.5.3
pkgrel=1
pkgdesc="A C++ library for reading, writing, creating and modifying Microsoft Excel (.xlsx) files (mingw-w64)"
arch=('any')
url="https://github.com/troldal/OpenXLSX"
license=('BSD-3-Clause')
depends=('mingw-w64-crt' 'mingw-w64-libzip' 'mingw-w64-pugixml' 'mingw-w64-boost')
makedepends=('mingw-w64-cmake')
options=('!buildflags' 'staticlibs' '!strip')
source=("https://codeberg.org/lars_uffmann/OpenXLSX/archive/v${pkgver}.tar.gz")
sha256sums=('6ce19123c66e47b7000386e5d8c4db877c6a6556f31596c496a99311ae42b5ef')

_architectures=${MINGW_W64_ARCHS:-x86_64-w64-mingw32}

prepare() {
  cd openxlsx
}

build() {
  cd "${srcdir}/openxlsx"
  for _arch in ${_architectures}; do
    ${_arch}-cmake -DCMAKE_UNITY_BUILD=OFF \
      -DOPENXLSX_LIBRARY_TYPE=SHARED \
      -DOPENXLSX_ENABLE_LIBZIP=ON \
      -DOPENXLSX_BUILD_SAMPLES=OFF \
      -DOPENXLSX_CREATE_DOCS=OFF \
      -DOPENXLSX_NOWIDE_STANDALONE=OFF \
      -DUSE_SYSTEM_LIBS=ON \
      -DOPENXLSX_INSTALL_SAMPLE_SOURCES=OFF \
      -DOPENXLSX_LOCAL_PACKAGES_ONLY=ON -DPREFER_STATIC=OFF -B build-${_arch} .
    cmake --build build-${_arch}
  done
}

package() {
  cd "$srcdir/openxlsx"
  for _arch in ${_architectures}; do
    DESTDIR="$pkgdir" cmake --build build-${_arch} --target install
    ${_arch}-strip --strip-unneeded "$pkgdir"/usr/${_arch}/bin/*.dll
    ${_arch}-strip -g "$pkgdir"/usr/${_arch}/lib/*.a
  done
}
