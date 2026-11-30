# Maintainer: Rumato Estorsky <@rumatoest at x.com>
pkgname=xepak
pkgdesc="Declarative REST,RPC,MCP server builder. TOML-backed DSL with optional Lua scripting. SQLite-based."
url="https://github.com/rustrum/xepak"
pkgrel=1
arch=('x86_64' 'aarch64')
license=('MIT')

pkgver="0.1.1"
_tag="v${pkgver}"

provides=('xepak')
depends=()
conflicts=()

source_x86_64=(
    "xepak-x86_64-${_tag}.tar.gz::https://github.com/rustrum/xepak/releases/download/${_tag}/xepak-x86_64-unknown-linux-gnu.tar.gz"
)
source_aarch64=(
    "xepak-aarch64-${_tag}.tar.gz::https://github.com/rustrum/xepak/releases/download/${_tag}/xepak-aarch64-unknown-linux-gnu.tar.gz"
)

# Architecture-specific checksums
sha256sums_x86_64=('a065b3057072543f6c69d104c1d73867b4ddc725d906ec3f02b6d58906c0b9eb')
sha256sums_aarch64=('2756a25c11d83ee0074c226e6ed712e43d5d57a0c081f39be6f9aa94d753fcc0')

package() {
  cd "${srcdir}"
  install -Dm755 "${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
}
