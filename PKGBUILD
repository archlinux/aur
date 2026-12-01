# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=comanda-bin
pkgver=0.0.261
pkgrel=1
pkgdesc="CLI-native orchestrator for AI agent workflows"
arch=('x86_64' 'aarch64')
url="https://github.com/kris-hansen/comanda"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/comanda-linux-amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/comanda-linux-arm64.zip")
sha256sums_x86_64=('c4220ad6bc41ad85e7467e189877837de6e410c93c14fbd654ebb00180a9a905')
sha256sums_aarch64=('60dd071fc0b598efd3a5188223ec8ec0e2b69aea28d94a4133d69705d1ad163e')

package() {
  install -Dm755 "comanda" "${pkgdir}/usr/bin/comanda"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
