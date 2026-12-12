# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-cli-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Agentic CLI for the Omni ecosystem (pre-built)"
arch=('x86_64')
url="https://cli.omni.dev"
license=('Apache-2.0')
depends=()
provides=('omnidotdev-cli')
conflicts=('omnidotdev-cli')
source=("$pkgname-$pkgver.tar.gz::https://github.com/omnidotdev/cli/releases/download/v$pkgver/omni-x86_64-unknown-linux-gnu.tar.gz"
        "$pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/omnidotdev/cli/v$pkgver/LICENSE.md")

package() {
  install -Dm755 "omni" "$pkgdir/usr/bin/omni"
  install -Dm644 "$pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('6ae0b0c5fdfd4fdaa1d760f4a1d706809e1cb0492566fac4f14d0c72581627b4'
            '64d90764a9baac9d5f0797d6d9a7dfb26823396df09c872557e971cf76cc0a92')
