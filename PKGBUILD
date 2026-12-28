# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=science-mcp-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Bounded scientific computing MCP server written in V (prebuilt binary)"
arch=('x86_64')
url="https://vlang-science.github.io/science-mcp/"
license=('MIT')
depends=('glibc')
provides=('science-mcp')
conflicts=('science-mcp')
options=('!strip' '!debug')
source_x86_64=("science-mcp-v${pkgver}-linux-x86_64.tar.gz::https://github.com/vlang-science/science-mcp/releases/download/v${pkgver}/science-mcp-v${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('3899b79a5e3290824cba35e65df93c91170021fd49ea17a6d066b85d45deef25')

package() {
  local root="${srcdir}/science-mcp-v${pkgver}-linux-x86_64"

  install -Dm755 "${root}/science-mcp" "${pkgdir}/usr/bin/science-mcp"
  install -Dm644 "${root}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
