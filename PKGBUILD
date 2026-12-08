# Maintainer: Syed Insaf <syedinsaf@proton.me>
pkgname=otaripper
pkgver=3.6.0
pkgrel=1
pkgdesc="Ultra-fast partition extractor for Android OTA files (source)"
arch=('x86_64' 'aarch64')
url="https://github.com/syedinsaf/otaripper"
license=('Apache-2.0')
depends=('xz')
makedepends=('rust')
provides=('otaripper')
conflicts=('otaripper-bin' 'otaripper-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('139a838ea6b0416870fd124ddff7125ab82c40a90739d33ea0ed9db220fb5d6e')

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
