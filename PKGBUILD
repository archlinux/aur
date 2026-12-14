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
sha256sums=('3ac102e329ef56a17f825c8ec3d0832a3ca3cb9f7fa9c680b8b856dfde135599')
sha512sums=('af522c84c347016ec76108ed80b6acc039bbbcf03a8c423e7566dc366a592d7b7ae1ecf51f5cf61769ce4b62ed90e130b38196dcabc68a91121c16266ceee380')
b2sums=('838f343b48fa6e692455c44b396e66d412de74dbff1447c0ea572fa8d10d3600c360f3c09bbd3138bda3f2420bef5c1fa627f31a942b22bde4c47b6029dc26de')

package() {
  install -Dm644 "${srcdir}/Chillax_Complete/Fonts/TTF/Chillax-Variable.ttf" \
    "${pkgdir}/usr/share/fonts/TTF/Chillax-Variable.ttf"

  install -Dm644 "${srcdir}/Chillax_Complete/License/FFL.txt" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
