# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rust-mcp-filesystem-bin
pkgver=0.5.1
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
sha256sums_x86_64=('db4c38a842e44897ea430ec8ead989c608c2a50e81425d12428da0318f9d2f0b')
sha256sums_aarch64=('b7a4bd7668231f5b3c4cb79229f42a47019b1d9805e855a37c5cdbb1478f5009')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rust-mcp-filesystem-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="rust-mcp-filesystem-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/rust-mcp-filesystem" "${pkgdir}/usr/bin/rust-mcp-filesystem"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
