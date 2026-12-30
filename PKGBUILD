# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cloudemu-bin
pkgver=2.17.0
pkgrel=1
pkgdesc="Local cloud provider simulator"
arch=('x86_64' 'aarch64')
url="https://github.com/stackshy/cloudemu"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cloudemu_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cloudemu_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('535269f2b881cd284079af74a2a0792e2b213fc594225f49ec15053db5ca59c7')
sha256sums_aarch64=('698f614c0bf90fce5b8286d695da308264d95850ca844484a45fcd3b1423f33f')

package() {
  install -Dm755 "cloudemu" "${pkgdir}/usr/bin/cloudemu"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
