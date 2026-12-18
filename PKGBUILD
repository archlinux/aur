# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>
pkgname=menutray-rs-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Application menu in the system tray (GTK4/SNI)'
arch=('x86_64')
url='https://github.com/zsh-ncursed/menutray-rs'
license=('MIT')
depends=('gtk4' 'librsvg' 'libdbusmenu-gtk3')
provides=('menutray-rs=0.1.1')
source_x86_64=("menutray-rs-0.1.1-x86_64.tar.gz::https://github.com/zsh-ncursed/menutray-rs/releases/download/v0.1.1/menutray-rs-0.1.1-x86_64.tar.gz")
sha256sums_x86_64=('44f211a059024e04b303886a5c4e58ce20363750b05f5344fa89cd0ce14c2052')

package() {
  install -Dm755 "$srcdir/menutray-rs-0.1.1-x86_64/menutray-rs" \
    "$pkgdir/usr/bin/menutray-rs"
  install -Dm755 "$srcdir/menutray-rs-0.1.1-x86_64/lib/menutray-rs/snixembed" \
    "$pkgdir/usr/lib/menutray-rs/snixembed"
  install -Dm644 "$srcdir/menutray-rs-0.1.1-x86_64/menutray-rs.desktop" \
    "$pkgdir/usr/share/applications/menutray-rs.desktop"
  install -Dm644 "$srcdir/menutray-rs-0.1.1-x86_64/menutray-rs.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/menutray-rs.svg"
  install -Dm644 "$srcdir/menutray-rs-0.1.1-x86_64/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/menutray-rs-0.1.1-x86_64/README.md" \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
