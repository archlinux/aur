# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mcpstore-bin
pkgver=2.3.9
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
sha256sums_x86_64=('45e02c202fecd4ed01dda17e4a13903559a473363dcb575eace274d9d0ce649f')
sha256sums_aarch64=('b3499c92935cf85ef11f7d00cccd5939a2b02b192b6f35c001bfc310fcdcc348')

package() {
  install -Dm755 "mcpstore" "${pkgdir}/usr/bin/mcpstore"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
