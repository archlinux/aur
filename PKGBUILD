# Maintainer: kralonur

pkgname=tlp-ui-rs-bin
pkgver=0.2.0
pkgrel=2
pkgdesc="Desktop editor for TLP power management settings"
arch=('x86_64')
url="https://github.com/kralonur/tlp-ui-rs"
license=('MIT OR Apache-2.0')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxcb' 'libxkbcommon'
         'libxkbcommon-x11' 'polkit' 'tlp' 'vulkan-icd-loader' 'wayland')
provides=("tlp-ui-rs=$pkgver")
conflicts=('tlp-ui-rs')
options=('!debug' '!strip')

source_x86_64=("$url/releases/download/v$pkgver/tlp-ui-rs-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('65ff37c3985cafc76507c792c1ec70823056b808ec7ef4fb747a457245755098')

package() {
  cd "$srcdir/tlp-ui-rs-v$pkgver-$CARCH-unknown-linux-gnu"
  install -Dm755 tlp-ui-rs "$pkgdir/usr/bin/tlp-ui-rs"
  sed 's|^Exec=.*|Exec=/usr/bin/tlp-ui-rs|' io.github.tlp_ui_rs.desktop |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/io.github.tlp_ui_rs.desktop"
  install -Dm644 io.github.tlp_ui_rs.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.tlp_ui_rs.svg"
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
