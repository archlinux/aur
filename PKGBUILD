# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agent-vm-bin
pkgver=0.3.2
pkgrel=1
pkgdesc="Run AI agents in safe VMs scoped to a local folder"
arch=('x86_64' 'aarch64')
url="https://github.com/sylvinus/agent-vm"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/agent-vm-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/agent-vm-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('83fccb347d3176ebbe524fe9487d279ea32ba112f510fd5824e663a06b23a618')
sha256sums_aarch64=('445597edfaf48faf511ceb6e196a19f9835374a0542cef8666b17a14f058c869')

package() {
  install -Dm755 "agent-vm-${pkgver}/agent-vm" "${pkgdir}/usr/bin/agent-vm"
  install -Dm644 "agent-vm-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "agent-vm-${pkgver}/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
