pkgname=faintly
pkgver=1.0.0
pkgrel=1
pkgdesc='Command-line client for the Faintly paste service'
arch=('x86_64' 'aarch64')
url='https://github.com/0atxl/faintly-cli'
license=('MIT')
# Keep GCC LTO objects out of Rust's native ring archive.
options=('!lto')
depends=('gcc-libs' 'glibc' 'ca-certificates')
makedepends=('cargo')
source=("https://static.crates.io/crates/${pkgname}/${pkgname}-${pkgver}.crate")
sha256sums=('fa013a670e9f49cfa5b6048a3b65198824ea5b072706bb050d1e474ccb6d010e')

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
