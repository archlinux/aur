# Maintainer: Zen Wen <zen.8841@gmail.com>
# Contributor: Andrew Rabert <ar@nullsum.net>

pkgname=jellyfin-desktop
pkgver=2.1.0_pre2
pkgrel=1
pkgdesc='Jellyfin Desktop Client'
arch=('i686' 'x86_64')
license=('GPL-2.0-only')
url='https://github.com/jellyfin/jellyfin-desktop'
depends=('mpv' 'mpvqt' 'libcec' 'sdl2' 'p8-platform' 'protobuf' 'qt6-webengine' 'qt6-declarative')
makedepends=('cmake' 'git' 'ninja' 'python')
#source=("https://github.com/jellyfin/jellyfin-desktop/archive/refs/tags/v${pkgver}.tar.gz")
# git rev-parse v${pkgver//_/-}
_tag=70930139f7ef0c59b6ac98e8d0be436953c79083
source=("git+https://github.com/jellyfin/jellyfin-desktop.git#tag=${_tag}")
sha256sums=('c7877f516c872e41cc0a2abec80a53c536d30ca0675e7f9a17b8aa7b3be268ab')

prepare() {
    cd "${srcdir}/jellyfin-desktop"
    git submodule update --init --recursive
}
build() {
    cd "${srcdir}/jellyfin-desktop"
    rm -rf build
    mkdir build
    cmake \
        -B build \
        -G Ninja \
        -DCMAKE_BUILD_TYPE='Release' \
        -DUSE_STATIC_MPVQT=ON \
        -DCMAKE_INSTALL_PREFIX='/usr/' \
        -DCMAKE_SKIP_RPATH=1 \
        -DQTROOT=build/qt \
        -Wno-author
    cmake --build build
}

package() {
    cd "${srcdir}/jellyfin-desktop"
    DESTDIR="${pkgdir}" cmake --install build
}
