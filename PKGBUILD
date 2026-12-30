# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-kiln
pkgver=0.2.2
pkgrel=1
pkgdesc="Zero-config source-to-image container builder"
arch=('x86_64')
url="https://kiln.omni.dev"
license=('Apache-2.0')
depends=()
makedepends=('cargo')
source=("https://github.com/omnidotdev/kiln/archive/v$pkgver.tar.gz")

build() {
  cd "kiln-$pkgver"
  cargo build --release
}

package() {
  cd "kiln-$pkgver"
  install -Dm755 "target/release/kiln" "$pkgdir/usr/bin/kiln"
  install -Dm644 "LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('0dd18d52967b52ff4f2f4222e7958499741f052407301d347f398d165692bd53')
