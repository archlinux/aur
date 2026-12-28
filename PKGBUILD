# Maintainer: Ateles <mutablethings@riseup.net>
# shellcheck shell=bash disable=SC2034,SC2154
pkgname=mddog
pkgver=2.1.0
pkgrel=1
pkgdesc="Read Markdown in your terminal like it's on GitHub or Obsidian, with big headings, diagrams, and math"
arch=('x86_64' 'aarch64')
url='https://github.com/qu8n/mddog'
license=('GPL-3.0')
depends=('libgcc')
optdepends=(
)
makedepends=('cargo' 'git')
provides=('mddog')
conflicts=('mddog')
source=("$pkgname::git+$url#tag=v${pkgver}")
sha256sums=('SKIP')
options=(!lto)

build() {
    cd "$srcdir/$pkgname" || exit 1
    cargo build --release --locked
}

package() {
    cd "$srcdir/$pkgname" || exit 1
    install -Dm755 'target/release/mdd' "$pkgdir/usr/bin/mdd"
    install -Dm644 'LICENSE'            "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 'README.md'          "$pkgdir/usr/share/doc/$pkgname/README.md"
}
