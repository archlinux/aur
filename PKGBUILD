# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=toulbar2
pkgver=1.4.0
pkgrel=1
pkgdesc="Exact solver for cost function networks, weighted CSPs and graphical models"
arch=('x86_64' 'aarch64')
url="https://github.com/toulbar2/toulbar2"
license=('MIT')
depends=('boost-libs' 'glibc' 'gmp' 'jemalloc' 'libgcc' 'libstdc++' 'xz')
makedepends=('boost' 'cmake')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('e7a6f122995a4e11c48301d74dfd1626d355498038f9956385e367a786d26b66')

prepare() {
  cd "${pkgname}-${pkgver}"
  # Build for the configured architecture, not for the CPU of the build machine.
  sed -i 's/ -march=native//' CMakeLists.txt
  # The release still carries the previous version string.
  sed -i "s/^#define Toulbar_VERSION .*/#define Toulbar_VERSION \"${pkgver}\"/" src/ToulbarVersion.hpp
  # The build never copies the manual page to where the install step expects it.
  sed -i 's|${CMAKE_CURRENT_BINARY_DIR}/toulbar2.1 DESTINATION|${CMAKE_CURRENT_SOURCE_DIR}/man/toulbar2.1 DESTINATION|' CMakeLists.txt
}

build() {
  cmake -B build -S "${pkgname}-${pkgver}" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCOVER_TEST=OFF
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  cd "${pkgname}-${pkgver}"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
