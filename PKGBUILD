pkgname=unosolver
pkgver=2.9.3
pkgrel=1
pkgdesc='Unifying Nonlinear Optimization: composable framework for nonlinearly constrained optimization'
arch=(x86_64)
url='https://github.com/cvanaret/Uno'
license=(MIT)
depends=(blas lapack highs glibc libgcc libstdc++)
makedepends=(cmake gcc-fortran pkgconf)
optdepends=('metis: METIS support'
            'mumps-seq: MUMPS linear solver support (sequential)')
source=("Uno-$pkgver.tar.gz::https://github.com/cvanaret/Uno/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('abe9f63c1c1c82623aa56b76e8319bfee800d3a03cf75ced4fc05ac5619c8699')

build() {
  cd Uno-$pkgver
  cmake -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_STATIC_LIBS=OFF \
    -DBUILD_SHARED_LIBS=ON \
    -DBLA_VENDOR=Generic \
    -DHIGHS_INCLUDE_DIR=/usr/include/highs .
  cmake --build build
}

package() {
  cd Uno-$pkgver
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
