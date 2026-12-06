# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mcp-1c-bin
pkgver=1.25.1
pkgrel=1
pkgdesc="MCP server for 1C:Enterprise configurations and BSL code generation"
arch=('x86_64' 'aarch64')
url="https://github.com/feenlace/mcp-1c"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/feenlace/mcp-1c/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/mcp-1c-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/mcp-1c-linux-arm64")
sha256sums=('3683c196c497b7ebe29f36a6dad5044a1cef73162e0ef934904fdfce311ee8e5')
sha256sums_x86_64=('dc8ed21a0cdf5af42a6a878c4ee0db93e39758e2c90e857082458e6181861630')
sha256sums_aarch64=('6d8f0b306b03e6291e3be3047a54f9c6d4ae1f690459ab005dba4e67221bb5e9')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/mcp-1c"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
