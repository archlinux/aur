# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gograph-bin
pkgver=1.7.36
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
sha256sums_x86_64=('d9b21d7c7d3ec4d2d61676b28db3636c6555b65effd4dfcef330a1eb63461c24')
sha256sums_aarch64=('fbe1da73b3f06df57fe44342d064a073fd177dd9e65a5b805ca7a9a131c87569')

package() {
  install -Dm755 "gograph" "${pkgdir}/usr/bin/gograph"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
