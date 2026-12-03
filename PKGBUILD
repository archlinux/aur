pkgname=mingw-w64-unosolver
pkgver=2.9.3
pkgrel=1
pkgdesc='Unifying Nonlinear Optimization: composable framework for nonlinearly constrained optimization (mingw-w64)'
arch=(any)
url='https://github.com/cvanaret/Uno'
license=(MIT)
depends=(mingw-w64-blas mingw-w64-lapack mingw-w64-highs)
makedepends=('mingw-w64-cmake')
options=('!strip' '!buildflags' 'staticlibs')
optdepends=('metis: METIS support'
            'mumps-seq: MUMPS linear solver support (sequential)')
source=("Uno-$pkgver.tar.gz::https://github.com/cvanaret/Uno/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('abe9f63c1c1c82623aa56b76e8319bfee800d3a03cf75ced4fc05ac5619c8699')

_architectures=${MINGW_W64_ARCHS:-x86_64-w64-mingw32}

build() {
  cd Uno-$pkgver
  for _arch in ${_architectures}; do
    ${_arch}-cmake -DBUILD_STATIC_LIBS=OFF -DBLA_VENDOR=Generic -DHIGHS_INCLUDE_DIR=/usr/${_arch}/include/highs -B build-${_arch} .
    cmake --build build-${_arch}
  done
}

package() {
  cd Uno-$pkgver
  for _arch in ${_architectures}; do
    DESTDIR="${pkgdir}" cmake --build build-${_arch} --target install
    ${_arch}-strip -g "${pkgdir}"/usr/${_arch}/lib/*.a
    ${_arch}-strip --strip-unneeded "${pkgdir}"/usr/${_arch}/bin/*.dll
  done
}
