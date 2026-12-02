pkgname=coin-or-shot
pkgver=2.0.0
pkgrel=1
pkgdesc='Supporting Hyperplane Optimization Toolkit for mixed-integer nonlinear optimization'
arch=(x86_64)
url='https://shotsolver.dev/'
license=(EPL-2.0)
groups=(coin-or)
depends=(coin-or-cbc coin-or-ipopt gcc-libs glibc highs)
makedepends=(cmake git pkgconf)
source=("git+https://github.com/coin-or/SHOT.git#tag=v$pkgver")
sha256sums=('SKIP')

prepare() {
  cd SHOT
  git submodule update --init -- ThirdParty/spdlog ThirdParty/CppAD ThirdParty/eigen
}

build() {
  cd SHOT
  cmake -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DUSE_EXTERNAL_HIGHS=ON \
    -DHIGHS_EXTERNAL_DIR=/usr \
    -DHAS_GAMS=OFF \
    -DHAS_CPLEX=OFF \
    -DHAS_GUROBI=OFF .
  cmake --build build
}

package() {
  cd SHOT
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
