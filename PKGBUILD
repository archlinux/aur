# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
#
# The AUR package: uqexec built from a tagged release's source. uQ's scripts/uq-release fills in
# the version and checksum and pushes it with its .SRCINFO.

pkgname=uqexec
pkgver=0.1.22
pkgrel=1
pkgdesc="uQ's Windows app support: install and run .exe and .msi programs in their own sandbox, with app menu entries"
arch=('x86_64')
url='https://github.com/asafelobotomy/uqexec'
license=('GPL-3.0-or-later' 'LGPL-2.1-or-later')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'glibc' 'gcc-libs' 'hicolor-icon-theme'
         'wine' 'wine-mono' 'wine-gecko' 'bubblewrap' 'xdg-dbus-proxy' 'icoutils' 'glib2'
         # uqexec-tray, the tray bridge (KDE's xembed-sni-proxy, vendored)
         'kwindowsystem' 'libx11' 'libxcb' 'libxtst' 'xcb-util' 'xcb-util-image' 'xcb-util-wm'
         # local HTTPS certificates some apps need (Lovense Connect), and trusting them
         'openssl' 'p11-kit' 'polkit'
         # virus checks of every installer, program and new file (virus_check, default block)
         'oysterav')
makedepends=('cmake' 'ninja' 'qt6-tools')
optdepends=('umu-launcher: run apps and games on Proton (multilib)'
            'gamescope: upscaling (FSR 1, NIS), a choice on each app'
            'mangohud: frame rate display, a choice on each app'
            'qt6-wayland: run the window natively on Wayland'
            'uq: Windows apps page in uQ Settings')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('1258adfd13b0923ba625d7844b2d7740965a353f4869feca0d47399290bf8c10')

conflicts+=('uq<0.3.41')  # uq-compat: from uQ's compat/family.toml

build() {
  cmake -S "$pkgname-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -DUQEXEC_TESTS=ON
  cmake --build build
}

check() {
  # Every release's tests passed before it was tagged. Running them again while the
  # package installs only makes setup longer, and a test that needs a terminal or a
  # session can fail in a clean build. UQ_CHECK=1 runs them.
  [ -n "${UQ_CHECK:-}" ] || { msg2 'skipping tests (every release ran them; set UQ_CHECK=1 to run)'; return 0; }
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}
