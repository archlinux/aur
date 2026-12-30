# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=perles-bin
pkgver=0.9.4
pkgrel=1
pkgdesc="Terminal UI kanban and query tool for Beads issue tracking"
arch=('x86_64' 'aarch64')
url="https://github.com/zjrosen/perles"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/perles_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/perles_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b7e77d670b2e1bad51bbfc817a708e2c9083b2da2b4d05af394e08c9b524384b')
sha256sums_aarch64=('718d39d05174c3ca22e414f59ed4c563f79ef1c6291cb65ed48b89c1f05091ef')

package() {
  install -Dm755 "perles" "${pkgdir}/usr/bin/perles"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
