# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mcp-proxy-bin
pkgver=1.10.0
pkgrel=1
pkgdesc="MCP proxy that aggregates multiple MCP servers behind one HTTP server"
arch=('x86_64' 'aarch64')
url="https://github.com/tbxark/mcp-proxy"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mcp-proxy_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mcp-proxy_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('3372eaf7dfafc062b2c9dd92b71e6dcbbf173d5f4cbc1e927b672ff7b1bd761c')
sha256sums_aarch64=('154357df77fc1ba187134fdadbf5a5c7eabfaeb329296111683f7e2bbfb46744')

package() {
  install -Dm755 "mcp-proxy" "${pkgdir}/usr/bin/mcp-proxy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
