# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ogcode-bin
pkgver=0.61.0
pkgrel=1
pkgdesc="Local-first AI teammate and agent environment"
arch=('x86_64' 'aarch64')
url="https://github.com/prasenjeet-symon/ogcode"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ogcode_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ogcode_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('c3a8541fa4d9437a7a82a3feeb810f109891fc11a1a3987e85203324f572332c')
sha256sums_aarch64=('720ca8bfb82b5768fe532e0ab1690297dd8d5cd37c89712a936b7bc0afc44b04')

package() {
  install -Dm755 "ogcode" "${pkgdir}/usr/bin/ogcode"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
