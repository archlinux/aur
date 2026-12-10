# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mcp-proxy-bin
pkgver=1.8.0
pkgrel=1
pkgdesc="MCP proxy that aggregates multiple MCP servers behind one HTTP server"
arch=('x86_64' 'aarch64')
url="https://github.com/tbxark/mcp-proxy"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mcp-proxy_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mcp-proxy_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('5f1706bc0bb3f26c160323fd3bd55ece1198325c41002c2fcdbc995c374fce3e')
sha256sums_aarch64=('4a6e920024bf3f9583826184b30b13b6be6bde2341f173435de10c7b6226f3cf')

package() {
  install -Dm755 "mcp-proxy" "${pkgdir}/usr/bin/mcp-proxy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
