pkgname=mingw-w64-soplex
pkgver=8.1.1
pkgrel=1
pkgdesc="Sequential object-oriented simPlex (mingw-w64)"
arch=('any')
url='https://www.scipopt.org/'
license=(Apache-2.0)
depends=('mingw-w64-gmp' 'mingw-w64-mpfr' 'mingw-w64-onetbb' 'mingw-w64-papilo' 'mingw-w64-zlib' )
makedepends=('mingw-w64-cmake')
options=('staticlibs' '!strip' '!buildflags')
source=("https://github.com/scipopt/soplex/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('a92cab8330f3fef1e393da6b430254d8e447295fa2b62e1c18f0481777b270d0')

_architectures=${MINGW_W64_ARCHS:-x86_64-w64-mingw32}

build() {
  cd "${srcdir}/soplex-${pkgver}"
  for _arch in ${_architectures}; do
    ${_arch}-cmake -B build-${_arch} .
    cmake --build build-${_arch}
  done
}

package() {
  cd "${srcdir}/soplex-${pkgver}"
  for _arch in ${_architectures}; do
    DESTDIR="$pkgdir" cmake --build build-${_arch} --target install
    ${_arch}-strip --strip-unneeded "$pkgdir"/usr/${_arch}/bin/*.dll
    ${_arch}-strip -g "$pkgdir"/usr/${_arch}/lib/*.a
  done
}

