pkgname=skwd-paper-plasma
pkgver=1.0.1
pkgrel=1
pkgdesc='KDE Plasma wallpaper integration for Skwd Paper'
arch=(x86_64)
url='https://github.com/liixini/skwd-paper-plasma'
license=(MIT)
depends=(libdrm libglvnd plasma-workspace qt6-base qt6-declarative qt6-tools skwd-paper)
makedepends=(cmake extra-cmake-modules gcc pkgconf wayland-protocols)
options=(!debug !lto)
source=("$pkgname-1.0.1.tar.xz::https://github.com/liixini/skwd-wall/releases/download/v1.0.1/skwd-paper-plasma-1.0.1.tar.xz")
sha256sums=('a7c8064d4fb63383037df3741d855041795d4053951acd8a3d052fd09824632d')

build() {
  cmake -S "$srcdir/skwd-paper-plasma-1.0.1" -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
