# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=perles-bin
pkgver=0.9.1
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
sha256sums_x86_64=('6abf0179882e07a8ebe4878b8319a6fcb8464aac827c0f3f2d14169c45b46c35')
sha256sums_aarch64=('4258b16b8fd50a46c0a9a332ba8f96934d63c149c56e2611d67750ec015cabbd')

package() {
  install -Dm755 "perles" "${pkgdir}/usr/bin/perles"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
