# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=docktail-bin
pkgver=1.9.5
pkgrel=1
pkgdesc="Label-based Tailscale Services for Docker containers"
arch=('x86_64' 'aarch64')
url="https://github.com/marvinvr/docktail"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/docktail_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/docktail_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('054ad28e4449b2cc2e683a934a53006aa5981b74c3948fdca952ea8b669c326e')
sha256sums_aarch64=('50fd2dc987d905f9843f8d29eef8d9e1896425393f2a8a640928ad3ac23d042a')

package() {
  install -Dm755 "docktail" "${pkgdir}/usr/bin/docktail"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
