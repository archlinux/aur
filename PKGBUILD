# Maintainer: gimgiwer
pkgname=fwbridge-bin
pkgver=0.3.1
pkgrel=1
pkgdesc='Prebuilt Linux CLI for extracting BIOS and UEFI images and creating fwupd CAB archives'
arch=('x86_64')
url='https://github.com/gimgiwer/fwbridge'
license=('GPL-3.0-or-later')
depends=('glibc')
provides=('fwbridge')
conflicts=('fwbridge' 'fwbridge-git')
source=("$pkgname-$pkgver.tar.gz::https://github.com/gimgiwer/fwbridge/releases/download/v$pkgver/fwbridge-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('758fe27ed40f113062aee54078f36f887c716b9c2b6940090b9aa2260c176f5c')

package() {
  cd "$srcdir/fwbridge-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm0755 fwbridge "$pkgdir/usr/bin/fwbridge"
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
