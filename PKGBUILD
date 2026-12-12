# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>
pkgname=marktext-rs-bin
pkgver=0.1.4
pkgrel=1
pkgdesc='Быстрый редактор Markdown на Rust и WebKitGTK'
arch=('x86_64')
url='https://github.com/zsh-ncursed/marktext-rs'
license=('MIT')
depends=('gtk3' 'webkit2gtk-4.1')
provides=('marktext-rs=0.1.4')
conflicts=('marktext-rs')
options=(!strip !debug)
source_x86_64=("marktext-rs-0.1.4-x86_64.tar.gz::https://github.com/zsh-ncursed/marktext-rs/releases/download/v0.1.4/marktext-rs-0.1.4-x86_64.tar.gz")
sha256sums_x86_64=('0e01fc3d8bf864bf7db8ca8686e4c09e32cb564064bb0feaf2fd7450ab277e7f')

package() {
  install -Dm755 "$srcdir/marktext-rs-0.1.4-x86_64/marktext-rs" \
    "$pkgdir/usr/bin/marktext-rs"
  install -Dm644 "$srcdir/marktext-rs-0.1.4-x86_64/marktext-rs.desktop" \
    "$pkgdir/usr/share/applications/marktext-rs.desktop"
  install -Dm644 "$srcdir/marktext-rs-0.1.4-x86_64/marktext-rs.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/marktext-rs.svg"
  install -Dm644 "$srcdir/marktext-rs-0.1.4-x86_64/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/marktext-rs-0.1.4-x86_64/README.md" \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
