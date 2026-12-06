# Maintainer: Carlos Aznarán <caznaranl@uni.pe>
pkgname=xad
pkgver=2.3.0
pkgrel=1
pkgdesc="Comprehensive C++ library for automatic differentiation"
arch=(x86_64)
url="https://github.com/auto-differentiation/${pkgname}"
license=(AGPL-3.0-or-later)
depends=()
makedepends=(cmake)
# checkdepends=(gtest)
source=(${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz)
sha512sums=('4242dbf2a3acb9ddc8ab83d36938fb52baddae3bf4383f3f21d7912cde2acc876900a28e13bf041e05432c32de680b23a1c679ae6902028da78712977905468d')

build() {
  cmake \
    -S ${pkgname}-${pkgver} \
    -B build \
    -DBUILD_SHARED_LIBS=TRUE \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_CXX_STANDARD=17 \
    -DCMAKE_CXX_COMPILER=g++ \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DXAD_ENABLE_TESTS=OFF \
    -Wno-dev
  cmake --build build --target all
}

# check() {
#   ctest --test-dir build
# }

package() {
  DESTDIR="${pkgdir}" cmake --build build --target install
  install -Dm644 ${pkgname}-${pkgver}/LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
