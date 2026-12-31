# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-synapse-gateway-bin
pkgver=0.2.2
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
sha256sums=('f01be7484822f959020d90662c94f4cfd791d24aa788df3a4f88c6f2457abf9a'
            '64d90764a9baac9d5f0797d6d9a7dfb26823396df09c872557e971cf76cc0a92')
