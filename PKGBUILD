# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-eden
pkgver=0.2.1
pkgrel=1
pkgdesc="Developer onboarding preflight checks"
arch=('x86_64')
url="https://eden.omni.dev"
license=('Apache-2.0')
depends=()
makedepends=('cargo')
source=("https://github.com/omnidotdev/eden-cli/archive/v$pkgver.tar.gz")

build() {
  cd "eden-cli-$pkgver"
  cargo build --release
}

package() {
  cd "eden-cli-$pkgver"
  install -Dm755 "target/release/eden" "$pkgdir/usr/bin/eden"
  install -Dm644 "LICENSE.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('0133db5c3efd07af66f055b6445539761248dfbfcc6e8ad3d9e12e550f057c7a')
