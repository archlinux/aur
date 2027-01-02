# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-can-opener-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Open source anything (pre-built)"
arch=('x86_64')
url="https://canopener.omni.dev"
license=('Apache-2.0')
depends=()
provides=('omnidotdev-can-opener')
conflicts=('omnidotdev-can-opener')
source=("$pkgname-$pkgver.tar.gz::https://github.com/omnidotdev/can-opener/releases/download/v$pkgver/can-opener-x86_64-unknown-linux-gnu.tar.gz"
        "$pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/omnidotdev/can-opener/v$pkgver/LICENSE.md")

package() {
  install -Dm755 "can" "$pkgdir/usr/bin/can"
  install -Dm644 "$pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('56cd5ce2b3d60e0e2c9203f932b4bf3bdae0b5159c6add18531866b2c89df294'
            '64d90764a9baac9d5f0797d6d9a7dfb26823396df09c872557e971cf76cc0a92')
