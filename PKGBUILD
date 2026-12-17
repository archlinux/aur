# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>
pkgname=marktext-rs-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Быстрый редактор Markdown на Rust и WebKitGTK'
arch=('x86_64')
url='https://github.com/zsh-ncursed/marktext-rs'
license=('MIT')
depends=('gtk3' 'webkit2gtk-4.1')
provides=('marktext-rs=0.2.0')
conflicts=('marktext-rs')
options=(!strip !debug)
source_x86_64=("marktext-rs-0.2.0-x86_64.tar.gz::https://github.com/zsh-ncursed/marktext-rs/releases/download/v0.2.0/marktext-rs-0.2.0-x86_64.tar.gz")
sha256sums_x86_64=('1204ee20e1c3ad3af206615c5743e66e05950038fe7f96989f1b28dbb8bc5076')

package() {
  install -Dm755 "$srcdir/marktext-rs-0.2.0-x86_64/marktext-rs" \
    "$pkgdir/usr/bin/marktext-rs"
  install -Dm644 "$srcdir/marktext-rs-0.2.0-x86_64/marktext-rs.desktop" \
    "$pkgdir/usr/share/applications/marktext-rs.desktop"
  install -Dm644 "$srcdir/marktext-rs-0.2.0-x86_64/marktext-rs.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/marktext-rs.svg"
  install -Dm644 "$srcdir/marktext-rs-0.2.0-x86_64/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/marktext-rs-0.2.0-x86_64/README.md" \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
