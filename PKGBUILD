# Maintainer: Nischal Dahal (broisnees) <nischaldahal01395 at gmail dot com>
pkgname=smooly
pkgver=0.6.20
pkgrel=1
pkgdesc="Smooth scrolling, button remapping and gestures for any mouse"
arch=('x86_64' 'aarch64')
url="https://github.com/panelab/smooly"
license=('MIT' 'GPL-3.0-or-later' 'OFL-1.1')   # smooly is MIT; bundled cursors are GPL-3.0 / OFL
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'qt6-wayland' 'hicolor-icon-theme')   # qt6-wayland: native windows, no XWayland needed
makedepends=('cmake' 'ninja')
install=smooly.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('58137717b86e41bb1b9ff4d2859f9ec7f7e560117d365d9cd950d0a046cdacd8')

build() {
  cmake -S "$pkgname-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -DSMOOLY_UPDATER=OFF
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure -E loopback   # loopback needs /dev/uinput
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  cd "$pkgname-$pkgver/packaging/linux"
  # Older tags didn't install these through CMake.
  [ -e "$pkgdir/usr/lib/udev/rules.d/99-smooly-uinput.rules" ] || install -Dm644 99-smooly-uinput.rules "$pkgdir/usr/lib/udev/rules.d/99-smooly-uinput.rules"
  [ -e "$pkgdir/usr/lib/systemd/user/smooly.service" ] || install -Dm644 smooly.service "$pkgdir/usr/lib/systemd/user/smooly.service"
  [ -e "$pkgdir/usr/lib/modules-load.d/smooly.conf" ] || { install -dm755 "$pkgdir/usr/lib/modules-load.d"; echo uinput > "$pkgdir/usr/lib/modules-load.d/smooly.conf"; }
}
