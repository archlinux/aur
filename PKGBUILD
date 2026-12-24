# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mc-router-bin
pkgver=1.58.5
pkgrel=1
pkgdesc="Route Minecraft client connections to backend servers by requested address"
arch=('x86_64' 'aarch64')
url="https://github.com/itzg/mc-router"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mc-router_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mc-router_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('587a78ba176fb55f1aaf0b95ce71e068d855a9d1f579fae274295ff5db4c1d73')
sha256sums_aarch64=('5650384ecea46c1ef79fd2221568bd3c7678a46a7c1bd219aa9ada3b4af223ee')

package() {
  install -Dm755 "mc-router" "${pkgdir}/usr/bin/mc-router"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
