# Maintainer: nhumrich
pkgname=otop-bin
pkgver=0.4.0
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
sha256sums_x86_64=('896964b603cfc678c641021c072ae2a4a8727272df62171de3e99be76caff5ac')
sha256sums_aarch64=('66e5f1bd5f245dcfeeb3213245b6fd3bf9160c633f77b62ca58b1e0fe0de3f03')

package() {
  cd "otop-v$pkgver-$CARCH-unknown-linux-musl"
  install -Dm755 otop "$pkgdir/usr/bin/otop"
  install -Dm644 otop-record.service "$pkgdir/usr/lib/systemd/user/otop-record.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
