# Maintainer : Daniel Bermond <dbermond@archlinux.org>
# Contributor: Daniel Nagy <danielnagy at gmx de>

pkgname=libde265-git
pkgver=1.1.3.r4.g4fb298ec
pkgrel=1
pkgdesc='Open H.265 video codec implementation (git version)'
arch=('x86_64')
url='https://github.com/strukturag/libde265/'
license=('LGPL-3.0-or-later')
depends=(
    'glibc'
    'libgcc'
    'libstdc++')
makedepends=(
    'cmake'
    'ffmpeg'
    'git'
    'sdl2-compat'
    'qt5-base')
optdepends=(
    'ffmpeg: for sherlock265 tool'
    'qt5-base: for sherlock265 tool'
    'sdl2-compat: for dec265 tool')
provides=('libde265')
conflicts=('libde265')
source=('git+https://github.com/strukturag/libde265.git')
sha256sums=('SKIP')

pkgver() {
    git -C libde265 describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//'
}

build() {
    cmake -B build -S libde265 \
        -DCMAKE_BUILD_TYPE:STRING='None' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DENABLE_DECODER:BOOL='ON' \
        -DENABLE_ENCODER:BOOL='ON' \
        -DENABLE_SDL:BOOL='ON' \
        -DENABLE_SHERLOCK265:BOOL='ON' \
        -Wno-author
    cmake --build build

}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
