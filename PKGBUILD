# Maintainer: Ateles <mutablethings@riseup.net>
# shellcheck shell=bash disable=SC2034,SC2154
pkgname=lazyframe
pkgver=1.4.1
pkgrel=1
pkgdesc='terminal video editor for everyday ffmpeg tasks'
arch=('x86_64' 'aarch64')
url='https://github.com/programmersd21/lazyframe'
license=('GPL-3.0')
depends=('libgcc')
optdepends=(
)
makedepends=('cargo' 'git')
provides=('lazyframe')
conflicts=('lazyframe')
source=("$pkgname::git+$url#tag=v${pkgver}")
sha256sums=('SKIP')
options=(!lto)

build() {
    cd "$srcdir/$pkgname" || exit 1
    cargo build --release --locked
}

package() {
    cd "$srcdir/$pkgname" || exit 1
    install -Dm755 'target/release/lazyframe' "$pkgdir/usr/bin/lazyframe"
    install -Dm644 'LICENSE'                  "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 'README.md'                "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 'CHANGELOG.md'             "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
    install -Dm644 'SUPPORT.md'               "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
    cp -r          'docs'                     "$pkgdir/usr/share/doc/$pkgname/"
}
