# Maintainer: EclexticDev <eclexticdev@gmail.com>
pkgname='ttf-zodiak'
pkgdesc='Zodiak typeface by Indian Type Foundry'
pkgver=1.000
pkgrel=1
provides=('ttf-font')
arch=('any')
url='https://www.fontshare.com/fonts/zodiak'
license=('custom:ITF-FFL')
source=('Zodiak_Complete.zip::https://api.fontshare.com/v2/fonts/download/zodiak')
sha256sums=('c145c2aa3c4141e9ce5303c8bc1abe88ce456a612dee51e2e8994f165bbfbcc5')
sha512sums=('41a516d60e35b5c3ac2d4302117080aff7d5d3a51edf99b5d575cfda426f6cf50fbe7343358ae6d4fb3f7ab2f7ec56641f545d13c1f23ee2e412eab4a464c2c3')
b2sums=('cb92e574b6993350a151bcad57ec0baf9ece678a609b30d7d2b876190cce017fd35f5a6cc5b4bb9750bb15ebf4b213b5235af7f5535fbd4503de1714f8c30327')

package() {
  install -Dm644 "${srcdir}/Zodiak_Complete/Fonts/TTF/Zodiak-Variable.ttf" \
    "${pkgdir}/usr/share/fonts/TTF/Zodiak-Variable.ttf"

  install -Dm644 "${srcdir}/Zodiak_Complete/License/FFL.txt" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
