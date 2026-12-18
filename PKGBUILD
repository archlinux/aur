# Maintainer: Fred Junior <https://github.com/fredjunior54>
pkgname=lazydb-bin
pkgver=0.3.8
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
sha256sums_x86_64=('8d3109fbac1de08a2399b6d0e05307dc267ae673e4bf30cb26f9655e57c122af')
sha256sums_aarch64=('f675f2a503876db6d77d80db1da7437785fb34c4ae58b3706aaa9009138f58da')

package() {
  cd "$srcdir/lazydb_${pkgver}_${CARCH}-unknown-linux-gnu"
  install -Dm755 lazydb "$pkgdir/usr/bin/lazydb"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE
}
