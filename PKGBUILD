# Maintainer: username227 <gfrank227 [at] gmail [dot] com>
pkgname=monopoly-retro
pkgver=0.9.1
pkgrel=2
pkgdesc='Native Monopoly-style game with SDL3 graphical application and flexible rule selections'
arch=('x86_64')
url='https://github.com/username227/Monopoly-Retro'
license=('GPL-3.0-only')
depends=('glibc' 'libgcc'  'libstdc++' 'sdl3')
makedepends=('cmake' 'ninja' 'catch2')
conflicts=('monopoly-retro-git')
source=("${url}/releases/download/v${pkgver}/monopoly-retro-${pkgver}.tar.gz")
sha256sums=('c36d651eb1308b0ddcd4ee473b4639bccdb1aa5616f8c0451f78e71c7ca033f8')
options=(!debug)

build() {
    cmake -S Monopoly-Retro -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DBUILD_TESTING=OFF \
        -DPROPERTY_GAME_BUILD_GUI=ON \
        -DPROPERTY_GAME_FETCH_SDL3=OFF \
        -DPROPERTY_GAME_FETCH_CATCH2=OFF
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
