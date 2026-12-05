pkgname=tlp-ui-rs-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Desktop editor for TLP power management settings"
url="https://github.com/kralonur/tlp-ui-rs"
arch=('x86_64')
license=('MIT OR Apache-2.0')
depends=('tlp' 'polkit' 'gcc-libs' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
         'vulkan-icd-loader' 'wayland')
provides=("tlp-ui-rs=$pkgver")
conflicts=('tlp-ui-rs')
options=('!debug' '!strip')

source_x86_64=("$url/releases/download/v$pkgver/tlp-ui-rs-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('d793f01dc0427d3cd22649b994565d8c94a226a1e8cc147d73ed6aeff777bdd1')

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
