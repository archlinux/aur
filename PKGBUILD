# Maintainer: Ryan Ferreira <dev.ryanmferreira@outlook.com>
pkgname=pig-appimage-manager
pkgver=0.1.0.r0.g50b206f
pkgrel=1
pkgdesc="AppImage manager written in C++ and gtkmm-4.0 (development version)"
arch=('x86_64')
url="https://github.com/ryanmferreira/pig-appimage-manager-gtk"
license=('GPL-3.0-or-later')
depends=('gtkmm-4.0' 'tomlplusplus' 'libappimage')
makedepends=('git' 'cmake' 'ninja' 'clang')

source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

# One day, I will create a stable release and a "-git" package, but for now,
# this is the only way to get the latest version of pig-appimage-manager.
# conflicts=('pig-appimage-manager')
# provides=('pig-appimage-manager')

pkgver() {
  cd "$pkgname"
  if git describe --long --abbrev=7 --tags >/dev/null 2>&1; then
    git describe --long --abbrev=7 --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf "0.1.0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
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
