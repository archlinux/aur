# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gograph-bin
pkgver=1.7.34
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
sha256sums_x86_64=('b1606e64ab03d713487f67341dcbdaf843729a99b745dd081c94ab98d2897c50')
sha256sums_aarch64=('0267a3fcf1ac90b74425120f83730bb15bf217db114b7e68aecd3f348dd8a234')

package() {
  install -Dm755 "gograph" "${pkgdir}/usr/bin/gograph"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
