# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agent-lsp-bin
pkgver=0.30.0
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
sha256sums_x86_64=('0f7b6816b42064d9d7fc206b662b824177d62543461cfe708829c0774e381fe6')
sha256sums_aarch64=('82bf34aefb68d17af844698b55269e2a4d44c6c74615eb0c321ae8b8d97ae684')

package() {
  install -Dm755 "agent-lsp" "${pkgdir}/usr/bin/agent-lsp"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
