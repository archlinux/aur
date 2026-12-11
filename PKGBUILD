# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>
pkgname=marktext-rs-bin
pkgver=0.1.3
pkgrel=1
pkgdesc='Быстрый редактор Markdown на Rust и WebKitGTK'
arch=('x86_64')
url='https://github.com/zsh-ncursed/marktext-rs'
license=('MIT')
depends=('gtk3' 'webkit2gtk-4.1')
provides=('marktext-rs=0.1.3')
conflicts=('marktext-rs')
options=(!strip !debug)
source_x86_64=("marktext-rs-0.1.3-x86_64.tar.gz::https://github.com/zsh-ncursed/marktext-rs/releases/download/v0.1.3/marktext-rs-0.1.3-x86_64.tar.gz")
sha256sums_x86_64=('346b5b03ce6a91884894ed9face310ad464b092da355466840968a040d27ae53')

package() {
  install -Dm755 "$srcdir/marktext-rs-0.1.3-x86_64/marktext-rs" \
    "$pkgdir/usr/bin/marktext-rs"
  install -Dm644 "$srcdir/marktext-rs-0.1.3-x86_64/marktext-rs.desktop" \
    "$pkgdir/usr/share/applications/marktext-rs.desktop"
  install -Dm644 "$srcdir/marktext-rs-0.1.3-x86_64/marktext-rs.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/marktext-rs.svg"
  install -Dm644 "$srcdir/marktext-rs-0.1.3-x86_64/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/marktext-rs-0.1.3-x86_64/README.md" \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
