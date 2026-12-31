# Maintainer: Syed Insaf <syedinsaf@proton.me>
pkgname=otaripper
pkgver=3.8.1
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
sha256sums=('ba98ef7c23e0a5e8ff82a47eab5453c3dfac4d7cb5dc824f1b7b4bd826e341b6')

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
