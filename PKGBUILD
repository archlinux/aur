# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mcpstore-bin
pkgver=2.3.4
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
sha256sums_x86_64=('0a2b28021747ca75ede33366ad94b8f4a8fc4996d405e2e084f1642485149e63')
sha256sums_aarch64=('4d3a880eb1c6b76291740e291257efa832e33ba525cb143b03d55a19bfaa5b79')

package() {
  install -Dm755 "mcpstore" "${pkgdir}/usr/bin/mcpstore"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
