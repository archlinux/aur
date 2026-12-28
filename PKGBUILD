# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=science-mcp-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Bounded scientific computing MCP server written in V (prebuilt binary)"
arch=('x86_64')
url="https://vlang-science.github.io/science-mcp/"
license=('MIT')
depends=('glibc')
provides=('science-mcp')
conflicts=('science-mcp')
options=('!strip' '!debug')
noextract=("science-mcp-${pkgver}-linux-x86_64")
source_x86_64=(
  "science-mcp-${pkgver}-linux-x86_64::https://github.com/vlang-science/science-mcp/releases/download/v${pkgver}/science-mcp-linux-x86_64"
  "science-mcp-${pkgver}-LICENSE::https://raw.githubusercontent.com/vlang-science/science-mcp/v${pkgver}/LICENSE"
)
sha256sums_x86_64=(
  '5072ee61778721bac7d0944249b3c55c203dbd7a5d966066d5f753a2cd9a890b'
  '68d94fd0e02c5d4dd38a3c02fa1babc9a4cb50a7e7893cca6afd477161d68564'
)

package() {
  install -Dm755 "${srcdir}/science-mcp-${pkgver}-linux-x86_64" "${pkgdir}/usr/bin/science-mcp"
  install -Dm644 "${srcdir}/science-mcp-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
