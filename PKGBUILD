# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-can-opener
pkgver=0.5.0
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
sha256sums=('0feee7415471f1b7da50dd42ae7ac2ce033aed9967e7826d6d1574ef05766e0a')
