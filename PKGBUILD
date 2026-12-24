# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=opentaint-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="Open-source taint analysis engine"
arch=('x86_64' 'aarch64')
url="https://github.com/seqra/opentaint"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/seqra/opentaint/v${pkgver}/LICENSE.md")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/opentaint-cli_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/opentaint-cli_linux_arm64.tar.gz")
sha256sums=('d045cb0a85d7df41ebe5392abc603e1772465ccf9c55cc208e839d3db5767490')
sha256sums_x86_64=('07ebe6ac9c54b4eaa834581aa4bc230c599113cd8350798b1423c04a326b3bde')
sha256sums_aarch64=('c3abf468af7aabbb22965343841dbf8d5406448dc95e263246ef09adc3e12125')

package() {
  install -Dm755 "opentaint" "${pkgdir}/usr/bin/opentaint"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
