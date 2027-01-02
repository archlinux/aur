# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-eden-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="Developer onboarding preflight checks (pre-built)"
arch=('x86_64')
url="https://eden.omni.dev"
license=('Apache-2.0')
depends=()
provides=('omnidotdev-eden')
conflicts=('omnidotdev-eden')
source=("$pkgname-$pkgver.tar.gz::https://github.com/omnidotdev/eden-cli/releases/download/v$pkgver/eden-x86_64-unknown-linux-gnu.tar.gz"
        "$pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/omnidotdev/eden-cli/v$pkgver/LICENSE.md")

package() {
  install -Dm755 "eden" "$pkgdir/usr/bin/eden"
  install -Dm644 "$pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('83214a5fda309861dfd02e30f2131f795ca50e184c78be66a7f186b0f909b7bb'
            '64d90764a9baac9d5f0797d6d9a7dfb26823396df09c872557e971cf76cc0a92')
