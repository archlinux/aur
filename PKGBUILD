# Maintainer: <gfrank227 [at] gmail [dot] com>
pkgname=monopoly-retro-git
_pkgname=Monopoly-Retro
pkgver=v0.9.1.r4.g915261f
pkgrel=1
pkgdesc='Native Monopoly-style game with SDL3 graphical application'
arch=('x86_64')
url='https://github.com/username227/Monopoly-Retro'
license=('GPL-3.0-only')
depends=('glibc' 'libgcc'  'libstdc++' 'sdl3')
makedepends=('git' 'cmake' 'ninja' 'catch2')
conflicts=('monopoly-retro')
source=("git+https://github.com/username227/Monopoly-Retro.git")
sha256sums=('SKIP')
options=(!debug)
pkgver() {
  cd "$_pkgname"
  git describe --long --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cmake -S Monopoly-Retro -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DBUILD_TESTING=ON \
        -DPROPERTY_GAME_BUILD_GUI=ON \
        -DPROPERTY_GAME_FETCH_SDL3=OFF \
        -DPROPERTY_GAME_FETCH_CATCH2=OFF
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure --no-tests=error
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
