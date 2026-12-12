# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agent-lsp-bin
pkgver=0.28.0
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
sha256sums_x86_64=('94c3f99da0e50eb4d0a409b68028f9d964afd314dc0619e3ce2c4a6e290a7903')
sha256sums_aarch64=('8160d8933eefcaddbe2c622adc552cef04925519519b68f4774d5801d671f0c5')

package() {
  install -Dm755 "agent-lsp" "${pkgdir}/usr/bin/agent-lsp"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
