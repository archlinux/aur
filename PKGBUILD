# Maintainer: Fred Junior <https://github.com/fredjunior54>
pkgname=lazydb-bin
pkgver=0.3.7
pkgrel=2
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
sha256sums_x86_64=('ddb4837f0bc5409c41898d3de727d326974fddc526b48da2d16e7a8482857f7b')
sha256sums_aarch64=('cc09ba4aa42e30555261dc92fb5c2edc30711ee8ee7ca8fc1627a6d1e472c3c7')

package() {
  cd "$srcdir/lazydb_${pkgver}_${CARCH}-unknown-linux-gnu"
  install -Dm755 lazydb "$pkgdir/usr/bin/lazydb"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE
}
