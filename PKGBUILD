# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-run-cli
pkgver=0.2.0
pkgrel=1
pkgdesc="Self-hosting made simple"
arch=('x86_64')
url="https://run.omni.dev"
license=('Apache-2.0')
depends=()
makedepends=('cargo')
source=("https://github.com/omnidotdev/run-cli/archive/v$pkgver.tar.gz")

build() {
  cd "run-cli-$pkgver"
  cargo build --release
}

package() {
  cd "run-cli-$pkgver"
  install -Dm755 "target/release/run" "$pkgdir/usr/bin/run"
  install -Dm644 "LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('c56f0be1d7f0d293c1fff6bc4212c7a46a2c844b03668d8f7d414632845f8dd1')
