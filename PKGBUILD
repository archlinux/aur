# Maintainer: Umar Alfarouk <medrivia@gmail.com>

pkgbase=katagami
pkgname=('ttf-katagami' 'ttf-katagami-cjk')
pkgver=1.9.2
pkgrel=1
arch=('any')
url="https://github.com/Kevin-Liu-01/Katagami"
license=('OFL-1.1')
source=("Katagami-$pkgver.zip::https://github.com/Kevin-Liu-01/Katagami/releases/download/v$pkgver/Katagami-$pkgver.zip")
sha256sums=('c8f999d13776ab5c13c2b578e25baff5ce0c02890dfaf241c0cb1af110d59396')

package_ttf-katagami() {
  pkgdesc="Katagami type family: Sans, Round, Text, Serif and Mono (variable fonts)"
  install -Dm644 -t "$pkgdir/usr/share/fonts/$pkgname" "$srcdir/Katagami-$pkgver/"*.ttf
  install -Dm644 "$srcdir/Katagami-$pkgver/OFL.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_ttf-katagami-cjk() {
  pkgdesc="Katagami CJK companions (SC, TC, JP, KR) of the Katagami type family (variable fonts)"
  install -Dm644 -t "$pkgdir/usr/share/fonts/$pkgname" "$srcdir/Katagami-$pkgver/cjk/"*.ttf
  install -Dm644 "$srcdir/Katagami-$pkgver/OFL.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
