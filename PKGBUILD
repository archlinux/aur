# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=btas
pkgver=1.0.0
pkgrel=1
pkgdesc='Basic tensor algebra subroutines for C++'
arch=(any)
url=https://github.com/ValeevGroup/btas
license=(BSD-3-Clause)
depends=(blaspp lapackpp boost)
makedepends=(cmake ninja)
source=('btas-1.0.0.tar.gz::https://github.com/ValeevGroup/btas/archive/refs/tags/v1.0.0.tar.gz'
        'kit-cmake-d5c0a6f9.tar.gz::https://github.com/ValeevGroup/kit-cmake/archive/d5c0a6f9ff6dc97cbb5132912733e1eb1cf73f1e.tar.gz')
sha256sums=(759341a3330b46c47bb5fbf44456b7de83e8cc9c4de68faee02c34bcb985885c
            cdcbc0f21b6e4f091f071bfcf8928ca65637f2b43a337d359257e7ae7ff604ce)

prepare() {
  mv BTAS-1.0.0 source
  # Arch remaps __FILE__ into /usr/src/debug. CTest already runs in the fixture directory.
  sed -i 's/dirname(strdup(__FILE__))/"."/' source/unittest/{z,}tensor_cp_test.cc
}

build() {
  cmake -S source -B build -G Ninja -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib -DBUILD_TESTING=ON -DFETCHCONTENT_FULLY_DISCONNECTED=ON \
    -DFETCHCONTENT_SOURCE_DIR_VG_CMAKE_KIT="$srcdir/kit-cmake-d5c0a6f9ff6dc97cbb5132912733e1eb1cf73f1e" \
    -DENABLE_WFN91_LINALG_DISCOVERY_KIT=OFF -DBTAS_BUILD_DEPS_FROM_SOURCE=OFF
  cmake --build build
}

check() {
  export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 source/LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
