# Maintainer: Property Trading project
# Override _branch in your local copy to test a development branch.
pkgname=monopoly-retro
pkgver=0.9.1
pkgrel=1
pkgdesc='Native Monopoly-style game with SDL3 graphical application and flexible rule selections'
arch=('x86_64')
url='https://github.com/username227/Monopoly-Retro'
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
