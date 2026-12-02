# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rust-mcp-filesystem-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="Fast asynchronous MCP server for filesystem operations"
arch=('x86_64' 'aarch64')
url="https://github.com/rust-mcp-stack/rust-mcp-filesystem"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rust-mcp-filesystem-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rust-mcp-filesystem-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('cd206c97619187b6736d262490fdfdbf0dd90c13db728db0be5e5ded0768cd65')
sha256sums_aarch64=('9f2b775cd13e7d172d0c7d6306fab3d35958462d1e9bb17c6b5c96c3df49eb43')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rust-mcp-filesystem-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="rust-mcp-filesystem-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/rust-mcp-filesystem" "${pkgdir}/usr/bin/rust-mcp-filesystem"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
