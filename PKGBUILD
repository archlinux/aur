# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=macro-bin
pkgver=2026.12.12.0
pkgrel=1
pkgdesc="Macro is a unified workspace for teams: email, chat, docs, tasks, agents, calls, and CRM @-linked together with shared AI memory"
arch=('x86_64' 'aarch64')
url="https://github.com/macro-inc/macro"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/macro-inc/macro/v${pkgver}/LICENSE.txt")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/macrod-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/macrod-linux-aarch64.tar.gz")
sha256sums=('b1e2de6a24d704320f17b92555c0ee445f2b2af16dabfac6ec26d3fdb38588d5')
sha256sums_x86_64=('c2ee34bd613b54b66162464128b876fe5d0b4bad51c34805968216d117bd60eb')
sha256sums_aarch64=('08144ea1bdc3c9c1e8eb857c4536d1daa974a8878e1389224e15a7a1970cd75f')

package() {
  install -Dm755 "macrod" "${pkgdir}/usr/bin/macrod"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
