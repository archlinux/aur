# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-creator-cli
pkgver=0.2.0
pkgrel=1
pkgdesc="Omni Creator CLI: AI generation from the command line"
arch=('x86_64')
url="https://omni-creator.omni.dev"
license=('Apache-2.0')
depends=()
makedepends=('cargo')
source=("https://github.com/omnidotdev/creator-cli/archive/v$pkgver.tar.gz")

build() {
  cd "creator-cli-$pkgver"
  cargo build --release
}

package() {
  cd "creator-cli-$pkgver"
  install -Dm755 "target/release/omni-creator" "$pkgdir/usr/bin/omni-creator"
  install -Dm644 "LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855')
