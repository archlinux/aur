# Maintainer: ooxxcc <chinazp1@gmail.com>
pkgname=ida-mcp-bin
pkgver=9.5.4
pkgrel=1
pkgdesc="Headless IDA Pro MCP Server (Rust binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/blacktop/ida-mcp-rs"
license=('MIT')
provides=('ida-mcp')
conflicts=('ida-mcp')
options=('!debug')

source_x86_64=("${pkgname}_${pkgver}_x86_64.tar.gz::https://github.com/blacktop/ida-mcp-rs/releases/download/v${pkgver}/ida-mcp_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}_${pkgver}_aarch64.tar.gz::https://github.com/blacktop/ida-mcp-rs/releases/download/v${pkgver}/ida-mcp_${pkgver}_linux_arm64.tar.gz")

sha256sums_x86_64=('6c37253c1418e2b2608edc80fb708acb09508bc779da3ff4d7c8f860c4c4438b')
sha256sums_aarch64=('5705d05e9da8709ac9ee7df9f3ae4252f39c5865577dfd0cb5e1f44d0291f957')

package() {
  install -Dm755 "${srcdir}/ida-mcp" "${pkgdir}/usr/bin/ida-mcp"
  install -Dm755 "${srcdir}/ida-mcp-bin" "${pkgdir}/usr/bin/ida-mcp-bin"

  if [ -f "${srcdir}/LICENSE" ]; then
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  fi
}
