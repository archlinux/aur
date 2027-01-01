# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-can-opener
pkgver=0.2.1
pkgrel=1
pkgdesc="Open source anything"
arch=('x86_64')
url="https://canopener.omni.dev"
license=('Apache-2.0')
depends=()
makedepends=('cargo')
source=("https://github.com/omnidotdev/can-opener/archive/v$pkgver.tar.gz")

build() {
  cd "can-opener-$pkgver"
  cargo build --release
}

package() {
  cd "can-opener-$pkgver"
  install -Dm755 "target/release/can" "$pkgdir/usr/bin/can"
  install -Dm644 "LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('a5c65624ccfbb49595af4816439f5c36dbf1ae7edafc4366c46838a5eae585e4')
