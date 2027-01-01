# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-can-opener-bin
pkgver=0.3.0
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
sha256sums=('d326db448f50922f660dfa58a1a932503039d67f858790f4996947ea3e676248'
            '64d90764a9baac9d5f0797d6d9a7dfb26823396df09c872557e971cf76cc0a92')
