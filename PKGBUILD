# Maintainer: Syed Insaf <syedinsaf@proton.me>
pkgname=otaripper
pkgver=3.8.0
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
sha256sums=('f71f68ada6cdf3684fe64a9c479dd914cfefbb8593659cfb87e5a244e7c371ac')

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
