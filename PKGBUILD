pkgname=mingw-w64-coin-or-shot
pkgver=2.0.0
pkgrel=1
pkgdesc='Supporting Hyperplane Optimization Toolkit for mixed-integer nonlinear optimization (mingw-w64)'
arch=(x86_64)
url='https://shotsolver.dev/'
license=(EPL-2.0)
groups=(coin-or)
depends=(mingw-w64-coin-or-cbc mingw-w64-coin-or-ipopt mingw-w64-highs)
makedepends=(mingw-w64-cmake git pkgconf)
options=('!strip' '!buildflags' 'staticlibs')
source=("git+https://github.com/coin-or/SHOT.git#tag=v$pkgver")
sha256sums=('SKIP')

_architectures=${MINGW_W64_ARCHS:-x86_64-w64-mingw32}

prepare() {
  cd SHOT
  git submodule update --init -- ThirdParty/spdlog ThirdParty/CppAD ThirdParty/eigen

  # SHOT/src/Model/NonlinearExpressions.h:981:30: error: 'M_PI' was not declared in this scope
  curl -L https://github.com/coin-or/SHOT/pull/357.patch | patch -p1

  # drop workaround for an old mingw bug
  curl -L https://github.com/ampl/mp/pull/294.patch | patch -p1 -d ThirdParty/ampl
}

build() {
  cd SHOT
  for _arch in ${_architectures}; do
    ${_arch}-cmake \
      -DCMAKE_CXX_EXTENSIONS=ON \
      -DUSE_EXTERNAL_HIGHS=ON \
      -DHIGHS_EXTERNAL_DIR=/usr/${_arch} \
      -DHAS_GAMS=OFF \
      -DHAS_CPLEX=OFF \
      -DHAS_GUROBI=OFF \
      -B build-${_arch} .
    cmake --build build-${_arch}
  done
}

package() {
  cd SHOT
  for _arch in ${_architectures}; do
    DESTDIR="${pkgdir}" cmake --build build-${_arch} --target install
    rm -r "${pkgdir}"/usr/${_arch}/share
    ${_arch}-strip -g "${pkgdir}"/usr/${_arch}/lib/*.a
    ${_arch}-strip --strip-unneeded "${pkgdir}"/usr/${_arch}/bin/*.dll
  done
}
