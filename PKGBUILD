# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>
pkgname=menutray-rs-bin
pkgver=0.1.4
pkgrel=1
pkgdesc='Application menu in the system tray (GTK4/SNI)'
arch=('x86_64')
url='https://github.com/zsh-ncursed/menutray-rs'
license=('MIT')
depends=('gtk4' 'librsvg')
provides=('menutray-rs=0.1.4')
source_x86_64=("menutray-rs-0.1.4-x86_64.tar.gz::https://github.com/zsh-ncursed/menutray-rs/releases/download/v0.1.4/menutray-rs-0.1.4-x86_64.tar.gz")
sha256sums_x86_64=('ee55b63e18f1041d76ae6a61aa4eb220547a4871b2a5bc53f12e70b660f20af6')

package() {
  install -Dm755 "$srcdir/menutray-rs-0.1.4-x86_64/menutray-rs" \
    "$pkgdir/usr/bin/menutray-rs"
  install -Dm644 "$srcdir/menutray-rs-0.1.4-x86_64/menutray-rs.desktop" \
    "$pkgdir/usr/share/applications/menutray-rs.desktop"
  install -Dm644 "$srcdir/menutray-rs-0.1.4-x86_64/menutray-rs.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/menutray-rs.svg"
  install -Dm644 "$srcdir/menutray-rs-0.1.4-x86_64/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/menutray-rs-0.1.4-x86_64/README.md" \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
