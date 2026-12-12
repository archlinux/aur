# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-creator-cli-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Omni Creator CLI: AI generation from the command line (pre-built)"
arch=('x86_64')
url="https://omni-creator.omni.dev"
license=('Apache-2.0')
depends=()
provides=('omnidotdev-creator-cli')
conflicts=('omnidotdev-creator-cli')
source=("$pkgname-$pkgver.tar.gz::https://github.com/omnidotdev/creator-cli/releases/download/v$pkgver/omni-creator-x86_64-unknown-linux-gnu.tar.gz"
        "$pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/omnidotdev/creator-cli/v$pkgver/LICENSE.md")

package() {
  install -Dm755 "omni-creator" "$pkgdir/usr/bin/omni-creator"
  install -Dm644 "$pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
            'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855')
