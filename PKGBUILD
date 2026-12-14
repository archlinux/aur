# Maintainer: EclexticDev <eclexticdev@gmail.com>
pkgname='ttf-clash-display'
pkgdesc='Clash Display typeface by Indian Type Foundry'
pkgver=1.000
pkgrel=1
provides=('ttf-font')
arch=('any')
url='https://www.fontshare.com/fonts/clash-display'
license=('custom:ITF-FFL')
source=('Clash_Display_Complete.zip::https://api.fontshare.com/v2/fonts/download/clash-display')
sha256sums=('87a8f3bcaff65f89721fdc23684a134e04e750a67ff79c43febbacb041902705')
sha512sums=('313969f09a3bb96aa68e46acc9a3b68efeccd3d40198118e99f0f9fef09ca9b8f7b2cf1d39bb7bb5cec699d6f8c30d63a12d9a18043d8620c2fd0be9dc38573e')
b2sums=('92bfc7cffa6a816c505a46cf4d51735f26d72349855ca20f9e8254003cc7a456ebf5997a00db8e66fd4b07a21b73de99715244aff1f5276a7040f4390e71a7d8')

package() {
  install -Dm644 "${srcdir}/ClashDisplay_Complete/Fonts/TTF/ClashDisplay-Variable.ttf" \
    "${pkgdir}/usr/share/fonts/TTF/ClashDisplay-Variable.ttf"

  install -Dm644 "${srcdir}/ClashDisplay_Complete/License/FFL.txt" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
