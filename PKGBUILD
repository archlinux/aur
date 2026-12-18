# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kubectl-radar-bin
pkgver=1.24.1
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
sha256sums_x86_64=('e38c82c0950c7d398621f6857cfa3e02ebc8db8d7283771683f7e6ed1423648b')
sha256sums_aarch64=('6cd8fb377d623586779a9ba1a8f76dd61150865e9ea17d01611062cfe190ed8f')

package() {
  install -Dm755 "kubectl-radar" "${pkgdir}/usr/bin/kubectl-radar"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
