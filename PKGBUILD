# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=comanda-bin
pkgver=0.0.263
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
sha256sums_x86_64=('e5d4a60256a599603d9f516c9213b6b5cf7a0d79fc46ad4d0c8bf399d30fe31f')
sha256sums_aarch64=('f6a12b2891fb0fddbd98acf76058a280c404f19863c959904e26b6bc536454a7')

package() {
  install -Dm755 "comanda" "${pkgdir}/usr/bin/comanda"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
