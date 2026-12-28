# Maintainer: Ateles <mutablethings@riseup.net>
# shellcheck shell=bash disable=SC2034,SC2154
pkgname=termtastic-git
pkgver=1.8.3.r0.g80fd4ef
pkgrel=1
pkgdesc='Feature-rich handmade Meshtastic console client'
arch=('x86_64' 'aarch64')
url='https://github.com/acelot/termtastic'
license=('GPL-3.0-only')
depends=('libgcc')
optdepends=()
makedepends=('cargo' 'git')
provides=('termtastic')
conflicts=('termtastic')
source=("$pkgname::git+$url")
sha256sums=('SKIP')
options=(!lto)

pkgver() {
    cd "$pkgname" || exit 1
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cd "$srcdir/$pkgname" || exit 1
    cargo build --release --locked
}

package() {
    cd "$srcdir/$pkgname" || exit 1
    install -Dm755 'target/release/termtastic' "$pkgdir/usr/bin/termtastic"
    install -Dm644 'LICENSE'                   "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 'README.md'                 "$pkgdir/usr/share/doc/$pkgname/README.md"
}
