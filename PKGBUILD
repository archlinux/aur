# Maintainer: nhumrich
pkgname=otop-bin
pkgver=0.3.0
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
sha256sums_x86_64=('94d7ceec77b6521be4e7818a5ca10b83e1966689cf0c19bce67d536085897e29')
sha256sums_aarch64=('542e83b20d99f157b33d7a35381c8f95ad0ba33f73469e8669379c9cbf9127a4')

package() {
  cd "otop-v$pkgver-$CARCH-unknown-linux-musl"
  install -Dm755 otop "$pkgdir/usr/bin/otop"
  install -Dm644 otop-record.service "$pkgdir/usr/lib/systemd/user/otop-record.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
