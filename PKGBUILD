# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rust-code-bin
pkgver=0.6.7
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
sha256sums_x86_64=('acc3709d1f2b9ad0f719d38ec9da58d35017efe2f20a0c8c818c53cd9e95aa6f')

package() {
  install -Dm755 "rust-code-linux-x86_64/rust-code" "${pkgdir}/usr/bin/rust-code"
  install -Dm644 "rust-code-linux-x86_64/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "rust-code-linux-x86_64/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
