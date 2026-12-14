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
sha256sums=('fa767deb8b2d588cf8c1c4542373d74a17b83bcd80e37f040de7d15971733325')
sha512sums=('616c7bb36b90307e440494d3536c12da036f31903d91cbfb51c4c79eba2ac1b17f84bce780b8760359b3e55dd32a80732840e477480a4c11d3cadb70687fb940')
b2sums=('8b44327ec25379538de21eb6cb7cd518f29ec34468cf11f74787822f40f52e3c6f2982353c26acadfa2e9fb15baf3e70f7506e6e9a808bc3ac3936d0318fefd3')

package() {
  install -Dm644 "${srcdir}/Chillax_Complete/Fonts/TTF/Chillax-Variable.ttf" \
    "${pkgdir}/usr/share/fonts/TTF/Chillax-Variable.ttf"

  install -Dm644 "${srcdir}/Chillax_Complete/License/FFL.txt" \
    -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
