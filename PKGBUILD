# Maintainer: Ryan Ferreira <dev.ryanmferreira@outlook.com>
pkgname=pig-appimage-manager
pkgver=0.1.0
pkgrel=1
pkgdesc="AppImage manager written in C++ and gtkmm-4.0"
arch=('x86_64')
url="https://github.com/ryanmferreira/pig-appimage-manager"
license=('GPL-3.0-or-later')
depends=('gtkmm-4.0')
makedepends=('cmake' 'ninja' 'clang')
source=("git+https://github.com/ryanmferreira/pig-appimage-manager.git#tag=v${pkgver}")
sha256sums=('SKIP')

build() {
  export CC=clang
  export CXX=clang++
  cmake -B build -S "$pkgname" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -G Ninja
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}