# Maintainer: EclexticDev <eclexticdev@gmail.com>
pkgname='ttf-sentient'
pkgdesc='Sentient typeface by Indian Type Foundry'
pkgver=1.000
pkgrel=1
provides=('ttf-font')
arch=('any')
url='https://www.fontshare.com/fonts/sentient'
license=('custom:ITF-FFL')
source=('Sentient_Complete.zip::https://api.fontshare.com/v2/fonts/download/sentient')
sha256sums=('b7c92a06142f63f2f942f358ea1b0c4b43ac98f4b7e09b01ee2f6128188f6003')
sha512sums=('6e496400b14d9ba92d36ac8d90b01f9bdfbf46fc5de0b01be205773026ed339473f34acaa6245cf1b67d444408b065782036446374a281387a02ff177b400dd8')
b2sums=('7ea3a829ab956a8ff2452cc7595ab33edcd362ca8021f1ff9c9cf565eec894f188256b548874522defb663966d4256fe21fc450605f9f9b84d323845aae33938')

package() {
  install -Dm644 "${srcdir}/Sentient_Complete/Fonts/TTF/Sentient-Variable.ttf" \
    "${pkgdir}/usr/share/fonts/TTF/Sentient-Variable.ttf"

  install -Dm644 "${srcdir}/Sentient_Complete/License/FFL.txt" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
