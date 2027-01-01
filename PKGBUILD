# Maintainer: nhumrich
pkgname=otop-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Terminal system monitor with pixel graphics, for terminals with the Kitty graphics protocol'
arch=('x86_64' 'aarch64')
url='https://github.com/nhumrich/otop'
license=('MIT')
provides=('otop')
conflicts=('otop')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/otop-v$pkgver-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/otop-v$pkgver-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('debdd68459a20139c637b169a39a60fdb62d4952dbf1fa01720f11c7558cac41')
sha256sums_aarch64=('d4f7bfb68a999fb2a01ae5743b2e5632d972f0f761205aa271048174eb576d9e')

package() {
  cd "otop-v$pkgver-$CARCH-unknown-linux-musl"
  install -Dm755 otop "$pkgdir/usr/bin/otop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
