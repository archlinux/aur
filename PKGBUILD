pkgname=faintly-mcp
pkgver=1.0.0
pkgrel=1
pkgdesc='Standard input and output MCP server for the Faintly paste service'
arch=('x86_64' 'aarch64')
url='https://github.com/0atxl/faintly-mcp'
license=('MIT')
# Keep GCC LTO objects out of Rust's native ring archive.
options=('!lto')
depends=('gcc-libs' 'glibc' 'ca-certificates')
makedepends=('cargo')
source=("https://static.crates.io/crates/${pkgname}/${pkgname}-${pkgver}.crate")
sha256sums=('50dac3aa535c773778933c72b66b93679fe7f9653d77e431f68d5765ccb80aa8')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked
}

build() {
  cd "$pkgname-$pkgver"
  cargo build --release --frozen
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
