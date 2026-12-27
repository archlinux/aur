# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rust-mcp-filesystem-bin
pkgver=0.5.2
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
sha256sums_x86_64=('0218e95905d8f709379650c4feeabe1b085057ef34d15f3f3357bfe66b40dc08')
sha256sums_aarch64=('2bcc6552404f3ea01eb5e691183f22c4e0fd49b051c54a8fc9816280ae1bd3cd')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rust-mcp-filesystem-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="rust-mcp-filesystem-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/rust-mcp-filesystem" "${pkgdir}/usr/bin/rust-mcp-filesystem"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
