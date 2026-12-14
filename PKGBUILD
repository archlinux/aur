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
sha256sums=('5fc712034edef36c68720199f841b305af9ad286de893ef0469fbb70dbb8737a')
sha512sums=('2e5193fdd8a508be3e960b862c6a88a1c156d6d92e99f51fe27aeda0ad2e2804ac75b040ca81b6dea933d495278d6e5882d6f6a8a862af7f3f8ee9b0863fdd1f')
b2sums=('0ef2ca6b9e7331a4468ea4d11de5645b82a83abc70c680a43dae8e3087cef47ea4783abfe51e5f7e58dd5bb1f6036818bc4d44ed6905b6116ad556b2c7123c9c')

package() {
  install -Dm644 "${srcdir}/Panchang_Complete/Fonts/TTF/Panchang-Variable.ttf" \
    "${pkgdir}/usr/share/fonts/TTF/Panchang-Variable.ttf"

  install -Dm644 "${srcdir}/Panchang_Complete/License/FFL.txt" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
