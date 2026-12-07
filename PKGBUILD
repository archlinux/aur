# Maintainer: ooxxcc <chinazp1@gmail.com>
pkgname=ida-mcp-bin
pkgver=9.5.2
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

sha256sums_x86_64=('50f20bbeccbac1bd6bf87ef6db392ea802174b6456a4572d7a931d7d48aaf693')
sha256sums_aarch64=('6cebc28f9f1845efec1ccd0c61ee0aeaf3bd89e1a52536db3ce5d12988a9b558')

package() {
  install -Dm755 "${srcdir}/ida-mcp" "${pkgdir}/usr/bin/ida-mcp"
  install -Dm755 "${srcdir}/ida-mcp-bin" "${pkgdir}/usr/bin/ida-mcp-bin"

  if [ -f "${srcdir}/LICENSE" ]; then
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  fi
}
