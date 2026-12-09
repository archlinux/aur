# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=quil-bin
pkgver=1.101.3
pkgrel=1
pkgdesc="Terminal multiplexer that restores your workspace across reboots"
arch=('x86_64' 'aarch64')
url="https://github.com/artyomsv/quil"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/quil_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/quil_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('99681e0172a09a1cb2810e19ff9470bbf8a6cebd9541355ead56e87c685e6c1a')
sha256sums_aarch64=('56948177781fa481e2e640ae651f107b21e0df53fe70b990a1ed7d95d3ea51f8')

package() {
  install -Dm755 "quil" "${pkgdir}/usr/bin/quil"
  install -Dm755 "quild" "${pkgdir}/usr/bin/quild"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
