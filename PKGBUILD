# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-beacon-gateway-bin
pkgver=0.3.0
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
sha256sums=('38e99a0c966f1bbb804f4a6962171e2b19eb53b9d562526b45b01f060fdc0b5e'
            '64d90764a9baac9d5f0797d6d9a7dfb26823396df09c872557e971cf76cc0a92')
