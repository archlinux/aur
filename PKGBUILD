# Maintainer: Umar Alfarouk <medrivia@gmail.com>

pkgname=ttf-amaron
pkgver=0.26
pkgrel=1
pkgdesc="Slab serif typeface for digital reading (wider variant of Bitter)"
arch=('any')
url="https://github.com/nicoverbruggen/amaron"
license=('OFL-1.1')
depends=()
source=("ttf-amaron-$pkgver.zip::https://github.com/nicoverbruggen/amaron/releases/download/v$pkgver/Amaron.zip"
  "LICENSE-$pkgver::https://raw.githubusercontent.com/nicoverbruggen/amaron/v$pkgver/LICENSE"
  "COPYRIGHT-$pkgver::https://raw.githubusercontent.com/nicoverbruggen/amaron/v$pkgver/COPYRIGHT")
sha256sums=('d49348bef0a01f47e6665766e36c5761392849950595c138adc3b896cf9450fc'
            'b4a1dd624f883654f8ece81ee8991241028c9ff467519c753ee4a51ce4abcb42'
            '0e3b91b6946e82f26bcce8824a08577ea674c01bc99d365786caf0cbd69fd1ad')

package() {
  install -Dm644 -t "$pkgdir/usr/share/fonts/$pkgname" "$srcdir"/Amaron-*.ttf

  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "COPYRIGHT-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/COPYRIGHT"
}
