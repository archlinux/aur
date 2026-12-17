# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ast-metrics-bin
pkgver=0.45.0
pkgrel=1
pkgdesc="Analyze code structure and complexity metrics"
arch=('x86_64' 'aarch64')
url="https://github.com/ast-metrics/ast-metrics"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ast-metrics/ast-metrics/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/ast-metrics_Linux_x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/ast-metrics_Linux_arm64")
sha256sums=('bff92c9773fb68f2b21f538ea9a2c7dd5bc3865b06577a141bc94f8b117fdcc1')
sha256sums_x86_64=('10cb055c095f41f90ef48f7f0d63e52e092579d9b064657f7371e93b4b0f82c5')
sha256sums_aarch64=('6cb63c0a269b71488515943524fbeffecd48eef09965966ee91b23842df916c9')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ast-metrics"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
