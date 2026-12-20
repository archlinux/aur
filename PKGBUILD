# Maintainer: gimgiwer
pkgname=fwbridge-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Prebuilt OEM Windows BIOS/UEFI package bridge for fwupd and UEFI Capsule-on-Disk'
arch=('x86_64')
url='https://github.com/gimgiwer/fwbridge'
license=('GPL-3.0-or-later')
depends=('glibc')
provides=('fwbridge')
conflicts=('fwbridge' 'fwbridge-git')
source=("$pkgname-$pkgver.tar.gz::https://github.com/gimgiwer/fwbridge/releases/download/v$pkgver/fwbridge-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('f34dd6b42ebc8a6c578b7a2bdcf5409ca6ed35a513bcbeede45a1e8fc2df8da6')

package() {
  cd "$srcdir/fwbridge-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm0755 fwbridge "$pkgdir/usr/bin/fwbridge"
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
