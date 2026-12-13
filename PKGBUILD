# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ccrider-bin
pkgver=1.21.0
pkgrel=1
pkgdesc="Search, browse and resume Claude Code sessions"
arch=('x86_64' 'aarch64')
url="https://github.com/neilberkman/ccrider"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/neilberkman/ccrider/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ccrider_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ccrider_${pkgver}_linux_arm64.tar.gz")
sha256sums=('8723ca4104cab48f19e73ca06f2b9a452921d75459215b66b15d1e765b0fcd00')
sha256sums_x86_64=('0e184146b2cb458501317731b78359269fd239f658286f9ec927841a7dbed6a8')
sha256sums_aarch64=('19923a0cd9e9095ce5b495730d203f460b5f413a07b984075430175a3cfdc9eb')

package() {
  install -Dm755 "ccrider" "${pkgdir}/usr/bin/ccrider"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
