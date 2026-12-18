# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kw1281test-bin
pkgver=1.0.15
pkgrel=1
pkgdesc="Test tool for the VW KW1281 diagnostic protocol"
arch=('x86_64' 'aarch64')
url="https://github.com/gmenounos/kw1281test"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/gmenounos/kw1281test/v${pkgver}/LICENSE.txt")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/kw1281test_${pkgver}_Linux-x64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/kw1281test_${pkgver}_Linux-Arm64.zip")
sha256sums=('6643da0f8a3756988ad9505e8ad972376bc4a86acc570bdee6eb9cd0ad6a90cf')
sha256sums_x86_64=('888166f1a8adc54bf0b30d212e44c76e8d8155c36b7191c2d333c99931b79627')
sha256sums_aarch64=('4672f57d5aeab3ab4514f1d42f28e46985168c951f1eac179df00529a0075172')

package() {
  install -Dm755 "kw1281test" "${pkgdir}/usr/bin/kw1281test"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
