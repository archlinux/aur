# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=phi-bin
pkgver=0.30.4
pkgrel=1
pkgdesc="Fast coding agent with sub-agents and MCP support"
arch=('x86_64' 'aarch64')
url="https://github.com/pulseaiclub/phi"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/phi_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/phi_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b15832c8f6ae91b5e79508932686aafde5004443bd78ad7db0c1c77120564e54')
sha256sums_aarch64=('c6f6e65cb65c684a670e22921241e26e46405632d60a7c7d94f50762108469e3')

package() {
  install -Dm755 "phi" "${pkgdir}/usr/bin/phi"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
