# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rust-code-bin
pkgver=0.6.6
pkgrel=1
pkgdesc="Terminal AI coding agent with a TUI, MCP support and tmux background tasks"
arch=('x86_64')
url="https://github.com/fortunto2/rust-code"
license=('MIT')
depends=('glibc' 'libgcc' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rust-code-linux-x86_64.tar.gz")
sha256sums_x86_64=('3f991a415955b915577ad56b50f0373fd3847657a8043be17baa058bbbd76864')

package() {
  install -Dm755 "rust-code-linux-x86_64/rust-code" "${pkgdir}/usr/bin/rust-code"
  install -Dm644 "rust-code-linux-x86_64/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "rust-code-linux-x86_64/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
