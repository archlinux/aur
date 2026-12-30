# Maintainer: Omni <team@omni.dev>
pkgname=omnidotdev-kiln-bin
pkgver=0.2.2
pkgrel=1
pkgdesc="Zero-config source-to-image container builder (pre-built)"
arch=('x86_64')
url="https://kiln.omni.dev"
license=('Apache-2.0')
depends=()
provides=('omnidotdev-kiln')
conflicts=('omnidotdev-kiln')
source=("$pkgname-$pkgver.tar.gz::https://github.com/omnidotdev/kiln/releases/download/v$pkgver/kiln-x86_64-unknown-linux-gnu.tar.gz"
        "$pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/omnidotdev/kiln/v$pkgver/LICENSE.md")

package() {
  install -Dm755 "kiln" "$pkgdir/usr/bin/kiln"
  install -Dm644 "$pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('9db7568fcf6b6b821d3e2434a1a88fb214f6b3933b991f1396857d8eb930cc09'
            '64d90764a9baac9d5f0797d6d9a7dfb26823396df09c872557e971cf76cc0a92')
