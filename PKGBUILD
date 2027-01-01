# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-can-opener
pkgver=0.2.0
pkgrel=1
pkgdesc="Turn closed source into open source"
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
sha256sums=('5e135f3b940aceb150e0c3c31aa7b813ae2f601c6ba657a618aa775a766a48cf')
