# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mcpstore-bin
pkgver=2.3.7
pkgrel=1
pkgdesc="Manage MCP services"
arch=('x86_64' 'aarch64')
url="https://github.com/ip2a/mcpstore"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mcpstore-v${pkgver}-linux-x64-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mcpstore-v${pkgver}-linux-arm64-gnu.tar.gz")
sha256sums_x86_64=('4b1a07845b5e67d76490002c0af15a29185352d8954848742fa5a2edd23f17fb')
sha256sums_aarch64=('71e280566096ee7a2bc99dc697e788c93ed2b9c02dbc478a211c5ead33943169')

package() {
  install -Dm755 "mcpstore" "${pkgdir}/usr/bin/mcpstore"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
