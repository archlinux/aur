# Maintainer: Fred Junior <https://github.com/fredjunior54>
pkgname=lazydb-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="A beautiful and convenient TUI database client with MCP support."
arch=('x86_64' 'aarch64')
url="https://github.com/yelog/lazydb"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
options=('!strip' '!debug')
provides=("lazydb=$pkgver")
conflicts=('lazydb')
source_x86_64=("${url}/releases/download/v${pkgver}/lazydb_${pkgver}_x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${url}/releases/download/v${pkgver}/lazydb_${pkgver}_aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('d10c9746f699660ce0d3d83875154cd619f46c3dcf60b2a055b78901f41b9ff5')
sha256sums_aarch64=('4f72608bafcdb1546d420a72ea5ce6a9f56ac68f4549de126dd173f814ba0bf4')

package() {
  cd "$srcdir/lazydb_${pkgver}_${CARCH}-unknown-linux-gnu"
  install -Dm755 lazydb "$pkgdir/usr/bin/lazydb"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE
}
