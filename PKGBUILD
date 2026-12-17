# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kubectl-radar-bin
pkgver=1.24.0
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
sha256sums_x86_64=('b3b5e0190cf732ace86395a7052067f54943df56f33b14d91577460d550ce6ca')
sha256sums_aarch64=('692f80db82624ffb9f277be705632fbe1c740124b2ca72c78a4804cdd2c7b58e')

package() {
  install -Dm755 "kubectl-radar" "${pkgdir}/usr/bin/kubectl-radar"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
