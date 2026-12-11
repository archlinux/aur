# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
#
# The AUR package: uqexec built from a tagged release's source. The release workflow writes the
# published copy (version and checksum filled in, plus .SRCINFO) into its `aur` artifact.

pkgname=uqexec
pkgver=0.1.12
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
            'qt6-wayland: run the window natively on Wayland'
            'uq: Windows apps page in uQ Settings')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('88df6ba5418edd0094e561a4cba660fcf01e7e35e308f6ba4cc0fef2b71e244c')

conflicts+=('uq<0.3.41')  # uq-compat: from uQ's compat/family.toml

build() {
  cmake -S "$pkgname-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -DUQEXEC_TESTS=ON
  cmake --build build
}

check() {
  # Every release's tests passed in CI before it was tagged. Running them again while the
  # package installs only makes setup longer, and a test that needs a terminal or a
  # session can fail in a clean build. UQ_CHECK=1 runs them.
  [ -n "${UQ_CHECK:-}" ] || { msg2 'skipping tests (CI runs them; set UQ_CHECK=1 to run)'; return 0; }
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}
