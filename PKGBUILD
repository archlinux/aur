# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=3d-new-era-ai-bin
pkgver=3.12.1
pkgrel=1
pkgdesc="Home design and floor plan editor with a built-in MCP server for AI agents"
arch=('x86_64')
url="https://github.com/leandrodaf/3d-new-era-ai"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/newera-linux-x64.tar.gz")
sha256sums_x86_64=('c9f6adf4fc8f6ad43f8bce40fe071ed732cef865c5e621de86ab64b4f8195106')

package() {
  install -Dm755 "newera/newera" "${pkgdir}/usr/bin/newera"
  install -Dm644 "newera/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "newera/LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "newera/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
