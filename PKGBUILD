pkgname=mingw-w64-cppad
pkgver=20260000.0
pkgrel=1
pkgdesc="A C++ Algorithmic Differentiation Package (mingw-w64)"
arch=(any)
url="https://github.com/coin-or/CppAD"
license=('GPL2')
depends=('mingw-w64-crt')
makedepends=('cmake')
makedepends=(mingw-w64-cmake)
options=('!strip' '!buildflags' 'staticlibs')
source=("$url/archive/$pkgver.tar.gz")
sha256sums=('41ec617bb1e4163da381aaa5083a152e033631e9b5e135ccdc3466aaa1dc9001')

_architectures=${MINGW_W64_ARCHS:-x86_64-w64-mingw32}

build() {
  cd CppAD-${pkgver}
  for _arch in ${_architectures}; do
    ${_arch}-cmake \
      -DCMAKE_BUILD_TYPE=Release \
      -Dcppad_static_lib=TRUE \
      -B build-${_arch} .
    cmake --build build-${_arch}
  done
}

package() {
  cd CppAD-${pkgver}
  for _arch in ${_architectures}; do
    DESTDIR="${pkgdir}" cmake --build build-${_arch} --target install
    rm -r "${pkgdir}"/usr/${_arch}/share
    ${_arch}-strip -g "${pkgdir}"/usr/${_arch}/lib/*.a
    #${_arch}-strip --strip-unneeded "${pkgdir}"/usr/${_arch}/bin/*.dll
  done
}


