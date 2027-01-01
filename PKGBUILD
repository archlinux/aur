# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-can-opener-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Turn closed source into open source (pre-built)"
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
sha256sums=('c10f67ae02127465d605ff38251083775ba5c416d5fc2d421a15db67a810702c'
            '64d90764a9baac9d5f0797d6d9a7dfb26823396df09c872557e971cf76cc0a92')
