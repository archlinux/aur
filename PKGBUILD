# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-synapse-gateway-bin
pkgver=0.2.3
pkgrel=1
pkgdesc="AI model router and gateway (pre-built)"
arch=('x86_64')
url="https://synapse.omni.dev"
license=('Apache-2.0')
depends=('gcc-libs' 'glibc')
provides=('omnidotdev-synapse-gateway')
conflicts=('omnidotdev-synapse-gateway')
source=("$pkgname-$pkgver.tar.gz::https://github.com/omnidotdev/synapse/releases/download/v$pkgver/synapse-x86_64-unknown-linux-gnu.tar.gz"
        "$pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/omnidotdev/synapse/v$pkgver/LICENSE.md")

package() {
  install -Dm755 "synapse" "$pkgdir/usr/bin/synapse"
  install -Dm644 "$pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('b5f75407f595f03e42de6de2e8e0cf2550458abd701d1a7cbdbead0c6ec36aba'
            '64d90764a9baac9d5f0797d6d9a7dfb26823396df09c872557e971cf76cc0a92')
