# Maintainer: EclexticDev <eclexticdev@gmail.com>
pkgname='ttf-panchang'
pkgdesc='Panchang typeface by Indian Type Foundry'
pkgver=1.000
pkgrel=1
provides=('ttf-font')
arch=('any')
url='https://www.fontshare.com/fonts/panchang'
license=('custom:ITF-FFL')
source=('Panchang_Complete.zip::https://api.fontshare.com/v2/fonts/download/panchang')
sha256sums=('41f42d14bd64025dc8ac0906a19cf47d5cb0ae151477bebe855761a958d623e8')
sha512sums=('bbcf832c30d90e344622ece4e2f39947e97886c4f6d3f14ec6f3ad618947d66bf5d6cf19ad7a68bbcd1fa73f1f3d8d224194a061aa30adcf435719f12dec7761')
b2sums=('de3a4f327e727f28e3c5551f9b8f478fed6f696ead6592a080537c31f6ac4da0bce0a2e9755bccab1af1cde95004661f52e4ba84f60d9daab1c93c6fd01ee386')

package() {
  install -Dm644 "${srcdir}/Panchang_Complete/Fonts/TTF/Panchang-Variable.ttf" \
    "${pkgdir}/usr/share/fonts/TTF/Panchang-Variable.ttf"

  install -Dm644 "${srcdir}/Panchang_Complete/License/FFL.txt" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
