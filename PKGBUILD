# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-beacon-gateway-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="Voice and messaging gateway for AI assistants (pre-built)"
arch=('x86_64')
url="https://beacon.omni.dev"
license=('Apache-2.0')
depends=('alsa-lib' 'gcc-libs' 'glibc' 'openssl')
provides=('omnidotdev-beacon-gateway')
conflicts=('omnidotdev-beacon-gateway')
source=("$pkgname-$pkgver.tar.gz::https://github.com/omnidotdev/beacon/releases/download/v$pkgver/beacon-x86_64-unknown-linux-gnu.tar.gz"
        "$pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/omnidotdev/beacon/v$pkgver/LICENSE.md")

package() {
  install -Dm755 "beacon" "$pkgdir/usr/bin/beacon"
  install -Dm644 "$pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('0261364d5ca4dc6955183abbc9ec8eb8f1118236e3b8424703a0450992b943d5'
            '64d90764a9baac9d5f0797d6d9a7dfb26823396df09c872557e971cf76cc0a92')
