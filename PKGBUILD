# Maintainer: Fred Junior <https://github.com/fredjunior54>
pkgname=lazydb-bin
pkgver=0.4.1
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
sha256sums_x86_64=('9d9bd30300f6048d2da62d7fd691474b9a23e18b680aa3a87a1ea0075891ff75')
sha256sums_aarch64=('33093771fc9f51eef6e20444661d696aaa0ca9ac8afb08deb66631b70d34c1f8')

package() {
  cd "$srcdir/lazydb_${pkgver}_${CARCH}-unknown-linux-gnu"
  install -Dm755 lazydb "$pkgdir/usr/bin/lazydb"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE
}
