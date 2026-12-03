# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gograph-bin
pkgver=1.7.33
pkgrel=1
pkgdesc="Go static analysis and call-graph CLI with an MCP server"
arch=('x86_64' 'aarch64')
url="https://github.com/ozgurcd/gograph"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gograph_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gograph_Linux_arm64.tar.gz")
sha256sums_x86_64=('e88bfed68e5e82d8018801defa651bb1a92ffd76cf0df06db3267e0ab7531299')
sha256sums_aarch64=('e9821807f1cfcd07abf29ecdc31e4c7f8a0720af0158d40b81632df443c97a6e')

package() {
  install -Dm755 "gograph" "${pkgdir}/usr/bin/gograph"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
