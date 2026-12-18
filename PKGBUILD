# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agent-lsp-bin
pkgver=0.29.0
pkgrel=1
pkgdesc="MCP server that orchestrates language servers for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/blackwell-systems/agent-lsp"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/blackwell-systems/agent-lsp/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/agent-lsp_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/agent-lsp_linux_arm64.tar.gz")
sha256sums=('a0a5e156f85c30d7b1dbf2427dc376b2bc84052d5aa3e95e6d6b0e7f42cf379a')
sha256sums_x86_64=('4efee1279f97c2154ac5498916f8737b82c61c7b4cc75c186e7dca3245959db3')
sha256sums_aarch64=('cb14e1e7bd1637b922ece69c4a3bee2c78fb28707732b150a4e1c523708cf9bf')

package() {
  install -Dm755 "agent-lsp" "${pkgdir}/usr/bin/agent-lsp"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
