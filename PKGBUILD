# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=comanda-bin
pkgver=0.0.262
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
sha256sums_x86_64=('74995a018af0b2b3bf6c0cc6fa9195d7698dc84063e43115ed6dc059848ec927')
sha256sums_aarch64=('475dd1acb0202b7bd5987e6360eadae8b141569aa380933fdd7425f7942f278f')

package() {
  install -Dm755 "comanda" "${pkgdir}/usr/bin/comanda"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
