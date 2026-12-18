# Maintainer: Ryan Ferreira <dev.ryanmferreira@outlook.com>
pkgname=pig-appimage-manager
pkgver=0.1.0.r0.g3a2cf84 # Valor inicial; será sobrescrito pelo pkgver()
pkgrel=1
pkgdesc="AppImage manager written in C++ and gtkmm-4.0 (development version)"
arch=('x86_64')
url="https://github.com/ryanmferreira/pig-appimage-manager"
license=('GPL-3.0-or-later')
depends=('gtkmm-4.0' 'tomlplusplus')
makedepends=('cmake' 'ninja' 'clang')

source=("git+$url.git")
sha256sums=('SKIP')

# One day, I will create a stable release and a "-git package, but for now, this is the only way to get the latest version of pig-appimage-manager.
# conflicts=('pig-appimage-manager')
# provides=('pig-appimage-manager')

pkgver() {
  cd "$pkgname"
  git describe --long --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' || echo "0.r$(git rev-list --count HEAD).g$(git rev-parse --short HEAD)"
}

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
