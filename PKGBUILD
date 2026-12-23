# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mcp-1panel-bin
pkgver=2.0.2
pkgrel=1
pkgdesc="MCP server for 1Panel"
arch=('x86_64' 'aarch64')
url="https://github.com/1Panel-dev/mcp-1panel"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/1Panel-dev/mcp-1panel/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/mcp-1panel-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/mcp-1panel-linux-arm64")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('1d603a644fa1b6c7d8509c10dd045915acb6570a7b929babacc2f27fe3cba4a4')
sha256sums_aarch64=('c70f600c33e741f51168430c557d896822d4b110717f0975cc29095688157263')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/mcp-1panel"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
