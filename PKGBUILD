# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kubectl-radar-bin
pkgver=1.25.1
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
sha256sums_x86_64=('d388c4d10f381031ecf0c458b61187ed285cec4462de9624d31fb7670bcc81b8')
sha256sums_aarch64=('67a52db52c1ab01c67ac28065ad977fecf491c9ad27b13a9b6e4895d2d94cfbc')

package() {
  install -Dm755 "kubectl-radar" "${pkgdir}/usr/bin/kubectl-radar"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
