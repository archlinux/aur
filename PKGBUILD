# Maintainer: xscriptor <x@xscriptor.com>
pkgname=xtop-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="A TUI system monitor written in Rust for X (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/xtop-cli/xtop"
license=('GPL-3.0-or-later')
depends=('gcc-libs')
provides=('xtop')
conflicts=('xtop' 'xtop-git')
source_x86_64=("$url/releases/download/v${pkgver}/xtop-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('8b5db75e1bde55f585d62f44934da369df25c539aec201fe43a9b21a31f9c552')
source_aarch64=("$url/releases/download/v${pkgver}/xtop-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('d83580cfb41c279619390ab19298a9afce727b48cfc9f23b953d177616425fca')

package() {
  install -Dm755 "$srcdir/xtop" "$pkgdir/usr/bin/xtop"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "$srcdir/CHANGELOG.md" "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
}
