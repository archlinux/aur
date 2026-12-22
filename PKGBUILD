# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openings-mcp-bin
pkgver=0.18.0
pkgrel=1
pkgdesc="MCP server that searches job boards and career sites"
arch=('x86_64' 'aarch64')
url="https://github.com/amikai/openings-mcp"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/openings-mcp_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/openings-mcp_linux_arm64.tar.gz")
sha256sums_x86_64=('bdf289a159e31eb0651b2da313556179a37e1177def93e8e1a25be855fe052d7')
sha256sums_aarch64=('b8ae6676fdec80377327b1646f2f2b42cb2f36f4c2b34e2ea213246aea2557d7')

package() {
  install -Dm755 "openings-mcp" "${pkgdir}/usr/bin/openings-mcp"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
