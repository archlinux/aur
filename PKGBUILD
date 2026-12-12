# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-cli
pkgver=0.7.0
pkgrel=1
pkgdesc="Agentic CLI for the Omni ecosystem"
arch=('x86_64')
url="https://cli.omni.dev"
license=('Apache-2.0')
depends=()
makedepends=('cargo')
source=("https://github.com/omnidotdev/cli/archive/v$pkgver.tar.gz")

build() {
  cd "cli-$pkgver"
  cargo build --release
}

package() {
  cd "cli-$pkgver"
  install -Dm755 "target/release/omni" "$pkgdir/usr/bin/omni"
  install -Dm644 "LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('a28118481bc0379035e750a85ee153b5f15d1f76bfa4fe4f770c651ad932791b')
