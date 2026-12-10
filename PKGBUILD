# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mcpd-bin
pkgver=0.9.0
pkgrel=1
pkgdesc="Declaratively define and run MCP tools across environments"
arch=('x86_64' 'aarch64')
url="https://github.com/mozilla-ai/mcpd"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mcpd_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mcpd_Linux_arm64.tar.gz")
sha256sums_x86_64=('f35bd517ebec4d1c3d4f41f5228dd7a99d6265a6d0b834b7998bc0e85d9681b3')
sha256sums_aarch64=('a6d9c96868159d85481866b99cc884c3c54e796d37098923768332ed7796d83f')

package() {
  install -Dm755 "mcpd" "${pkgdir}/usr/bin/mcpd"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
