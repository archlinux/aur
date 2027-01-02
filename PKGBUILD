# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hyphy3
pkgver=0.3.2
pkgrel=1
_eigenver=3.4.0
pkgdesc="Differentiable molecular evolution and selection analysis on genetic sequences"
arch=('x86_64' 'aarch64')
url="https://github.com/veg/hyphy-3"
license=('MIT' 'MPL-2.0')
depends=('glibc' 'libgcc' 'libstdc++' 'openmp' 'sqlite')
makedepends=('clang' 'cmake' 'ninja')
options=('!debug' '!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        "https://gitlab.com/libeigen/eigen/-/archive/${_eigenver}/eigen-${_eigenver}.tar.gz")
sha256sums=('646d9039b9fb13212a7a6272791c521dc4285996f5711c0007d736ed17072a6f'
            '8586084f71f9bde545ee7fa6d00288b264a2b7ac3607b974e54d13e7162c1c72')

build() {
  export CC=clang CXX=clang++
  cmake -B build -S "hyphy-3-${pkgver}" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_DISABLE_FIND_PACKAGE_Python=ON \
    -DFETCHCONTENT_SOURCE_DIR_EIGEN3="${srcdir}/eigen-${_eigenver}" \
    -DHYPHY3_BUILD_TESTS=OFF \
    -DHYPHY3_ENABLE_SQLITE=ON \
    -DHYPHY3_GIT_COMMIT="v${pkgver}" \
    -DHYPHY3_STANDALONE_SYMLINKS=ON \
    -DHYPHY3_X86_AVX2=OFF
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  cd "hyphy-3-${pkgver}"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
