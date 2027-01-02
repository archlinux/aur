pkgname=gitmun-shell-kde
pkgver=0.4.0
pkgrel=1
pkgdesc='Gitmun context menu for Dolphin'
arch=(x86_64)
url='https://github.com/cst8t/gitmun-shell'
license=(GPL-3.0-only)
depends=("gitmun-shell-core=$pkgver" dolphin glibc libgcc libstdc++ kcoreaddons kio qt6-base)
makedepends=(cmake)
source=("gitmun-shell-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a8beec94d24c8089eb8eb9795db87040d67d2f88316287137fef94d7f7500297')

build() {
  cmake -S "gitmun-shell-$pkgver/linux" -B build \
    -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_BUILD_TYPE=None -DBUILD_CORE=OFF -DBUILD_GNOME=OFF
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build --component kde
}
