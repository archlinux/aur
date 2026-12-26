# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kubectl-radar-bin
pkgver=1.25.0
pkgrel=1
pkgdesc="Kubernetes web UI and kubectl plugin with topology, event timeline, Helm, GitOps and an MCP server"
arch=('x86_64' 'aarch64')
url="https://github.com/skyhook-io/radar"
license=('Apache-2.0')
optdepends=('kubectl: run as the "kubectl radar" plugin')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/radar_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/radar_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('956f991734142d8225ea2b6de717295792b65cf4adf39bec929dbfd27ed09596')
sha256sums_aarch64=('4dcfc0cf7cd330a7a068120577de47f6043e7c777edc04a417b0352b83fb3141')

package() {
  install -Dm755 "kubectl-radar" "${pkgdir}/usr/bin/kubectl-radar"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
