# SPDX-License-Identifier: 0BSD
# Maintainer: maxboeer <maxboeer@users.noreply.github.com>
#
# Release package, built from a tagged version.

pkgname=droxid-afterimage
pkgver=0.1.0
pkgrel=1
pkgdesc="Cameras and screen shares of a Discord voice call as a click-through overlay"
arch=('x86_64' 'aarch64')
url="https://github.com/maxboeer/droxid-afterimage"
license=('GPL-3.0-or-later')
depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'qt6-base'
    'qt6-declarative'
    'qt6-multimedia'
    'qt6-svg' # image plugin that draws the tray and window icon
    'qt6-websockets'
    'layer-shell-qt'
    'kglobalaccel'
    'wayland'
    'hicolor-icon-theme'
)
makedepends=('cmake' 'ninja')
optdepends=('qqc2-desktop-style: native look of the settings window on KDE Plasma')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d8935bbf1bcda4d8945485a239e2f55164e829a992c87ae3d5d055514a43d522')

build() {
    cmake -S "$pkgname-$pkgver" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DBUILD_TESTING=ON
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
