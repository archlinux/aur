# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mcp-victorialogs-bin
pkgver=1.12.0
pkgrel=1
pkgdesc="MCP server for VictoriaLogs"
arch=('x86_64' 'aarch64')
url="https://github.com/VictoriaMetrics/mcp-victorialogs"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mcp-victorialogs_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mcp-victorialogs_Linux_arm64.tar.gz")
sha256sums_x86_64=('51eb531f9ebc42f8ea1820d7c37b8de573ea12ea335d191ea493e31a485074d5')
sha256sums_aarch64=('05279da63d06add11968858f8385011635e070666af4980703b38b25ec811360')

package() {
  install -Dm755 "mcp-victorialogs" "${pkgdir}/usr/bin/mcp-victorialogs"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
