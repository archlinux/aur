# Maintainer: Skiftsu <skiftsuemail at proton dot me>
pkgname=waoden
pkgver=0.1.0
pkgrel=1
pkgdesc="Desktop GUI client for managing Linux packages"
arch=('x86_64')
url="https://github.com/Skiftsu/waoden"
license=('GPL-3.0-or-later')
depends=(
    'cmark-gfm'
    'fontconfig'
    'glib2'
    'libarchive'
    'libgcc'
    'libqtxdg'
    'libstdc++'
    'man'
    'nvtop>=3.3.2'
    'qcoro'
    'qt6-base>=6.10'
    'qt6-declarative'
    'qt6-svg'
    'resvg'
    'syntax-highlighting'
    'systemd-libs'
    'yaml-cpp'
    'zlib'
)
makedepends=(
    'git'
    'cmake>=4.0'
    'ninja'
    'qt6-tools'
    'vulkan-headers'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b1297bf9fda93742353ae41a5c4aff76ba58f0bf38dc03380e44d817c832a4aa')

build() {
    cmake -B build -S "$srcdir/$pkgname-$pkgver" \
        -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DBUILD_TESTING=OFF \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
