# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=perles-bin
pkgver=0.9.3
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
sha256sums_x86_64=('88781744cf8c28d99892c2d013703fb684b92ed9fdb3221ed37ac042898618e0')
sha256sums_aarch64=('3c4dab71ca3925ae9e41f7b307d1df12db40bb68eccdcccb9f1fcab5c1798f22')

package() {
  install -Dm755 "perles" "${pkgdir}/usr/bin/perles"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
