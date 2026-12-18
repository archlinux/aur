# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>
pkgname=menutray-rs-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Application menu in the system tray (GTK4/SNI)'
arch=('x86_64')
url='https://github.com/zsh-ncursed/menutray-rs'
license=('MIT')
depends=('gtk4' 'librsvg')
provides=('menutray-rs=0.1.0')
source_x86_64=("menutray-rs-0.1.0-x86_64.tar.gz::https://github.com/zsh-ncursed/menutray-rs/releases/download/v0.1.0/menutray-rs-0.1.0-x86_64.tar.gz")
sha256sums_x86_64=('d274f399d11e32202d48bf32292cd911b1b609ca3378310f3570c0412328cbb7')

package() {
  install -Dm755 "$srcdir/menutray-rs-0.1.0-x86_64/menutray-rs" \
    "$pkgdir/usr/bin/menutray-rs"
  install -Dm644 "$srcdir/menutray-rs-0.1.0-x86_64/menutray-rs.desktop" \
    "$pkgdir/usr/share/applications/menutray-rs.desktop"
  install -Dm644 "$srcdir/menutray-rs-0.1.0-x86_64/menutray-rs.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/menutray-rs.svg"
  install -Dm644 "$srcdir/menutray-rs-0.1.0-x86_64/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/menutray-rs-0.1.0-x86_64/README.md" \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
