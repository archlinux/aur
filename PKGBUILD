# Maintainer:
# Contributor: acxz <akashpatel2008 at yahoo dot com>

pkgname=matplotplusplus
pkgver=1.2.2
pkgrel=2
pkgdesc="Matplot++: A C++ Graphics Library for Data Visualization"
arch=('x86_64')
url="https://alandefreitas.github.io/matplotplusplus"
license=('MIT')
depends=('fftw' 'glibc' 'gnuplot' 'libgcc' 'libjpeg-turbo' 'libpng' 'libstdc++' 'libtiff' 'zlib')
makedepends=('cimg' 'cmake' 'lapack')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/alandefreitas/matplotplusplus/archive/v${pkgver}.tar.gz")
sha256sums=('c7434b4fea0d0cc3508fd7104fafbb2fa7c824b1d2ccc51c52eaee26fc55a9a0')

build() {
    local cmake_options=(
        -B build
        -S "${pkgname}-${pkgver}"
        -W no-author
        -D CMAKE_BUILD_TYPE=None
        -D CMAKE_INSTALL_PREFIX=/usr
        -D BUILD_SHARED_LIBS=ON
        -D MATPLOTPP_BUILD_EXAMPLES=OFF
        -D MATPLOTPP_BUILD_TESTS=OFF
        -D MATPLOTPP_WITH_SYSTEM_CIMG=ON
    )
    cmake "${cmake_options[@]}"
    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build

    cd "${pkgname}-${pkgver}"
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
