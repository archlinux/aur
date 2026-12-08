# Maintainer: Syed Insaf <syedinsaf@proton.me>
pkgname=otaripper
pkgver=3.7.0
pkgrel=1
pkgdesc="Ultra-fast partition extractor for Android OTA files (source)"
arch=('x86_64' 'aarch64')
url="https://github.com/syedinsaf/otaripper"
license=('Apache-2.0')
depends=('xz')
makedepends=('cargo')
provides=('otaripper')
conflicts=('otaripper-bin' 'otaripper-git')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c4c78dea445c780269acc676202884612cc9eb5ce74acec80af5f8c9bc3ed1de')

build() {
  cd "$pkgname-$pkgver"
  cargo build --release --locked
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/otaripper" "$pkgdir/usr/bin/otaripper"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/otaripper/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/otaripper/README.md"
}
