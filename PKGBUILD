# Maintainer: Fred Junior <https://github.com/fredjunior54>
pkgname=lazydb-bin
pkgver=0.3.9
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
sha256sums_x86_64=('da19b74913ddd9239c04a65c97f9fa4e7b694b4bfcfe280f7e4a5fb78a84dc9f')
sha256sums_aarch64=('d4a6272277ab393268ce94ba235feacae6c8c6a5eef506c5ff6be1fb68355e4f')

package() {
  cd "$srcdir/lazydb_${pkgver}_${CARCH}-unknown-linux-gnu"
  install -Dm755 lazydb "$pkgdir/usr/bin/lazydb"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE
}
