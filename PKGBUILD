# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gograph-bin
pkgver=1.7.31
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
sha256sums_x86_64=('e5a75fdf0663e67a6a5b749bb5c9ed6fdf3eb65cc7aa55d71b5af1ba5ae07cc1')
sha256sums_aarch64=('c1ff6329859f2073b081fff55fdaf9b6e2cbc3db9b2e7e5bc1afd2de51d7888e')

package() {
  install -Dm755 "gograph" "${pkgdir}/usr/bin/gograph"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
