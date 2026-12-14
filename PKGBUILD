# Maintainer: EclexticDev <eclexticdev@gmail.com>
pkgname='ttf-chillax'
pkgdesc='Chillax typeface by Indian Type Foundry'
pkgver=1.000
pkgrel=1
provides=('ttf-font')
arch=('any')
url='https://www.fontshare.com/fonts/chillax'
license=('custom:ITF-FFL')
source=('Chillax_Complete.zip::https://api.fontshare.com/v2/fonts/download/chillax')
sha256sums=('d5d4fa75a69523d0bea5725dab23d9454b98105658f0e179147ea7933346198e')
sha512sums=('7cb69ff28bbc73fb542e49b9a4e11cc2ced5a3c5518ed1430684a0f108fd53b3cbdfb7b034e036a9216021a6728af4b25e1a8f53100cc9232c2b551d9f82efb7')
b2sums=('c69656c787742659b673e983ed5d6eaa4474e2cdf7f5f19ebee8e0fdcb801d40384d4ce1f598ddf9935558ef0140f2c622d2ce3c9ce9544910210974d488288f')

package() {
  install -Dm644 "${srcdir}/Chillax_Complete/Fonts/TTF/Chillax-Variable.ttf" \
    "${pkgdir}/usr/share/fonts/TTF/Chillax-Variable.ttf"

  install -Dm644 "${srcdir}/Chillax_Complete/License/FFL.txt" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
