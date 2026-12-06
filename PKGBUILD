# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=rust-blender-mcp-bin
_pkgname=rust-blender-mcp
pkgver=0.2.3
pkgrel=1
pkgdesc="MCP server for Blender, with 26 typed tools over a native in-Blender bridge"
arch=('x86_64' 'aarch64')
url="https://github.com/EL4CTEO/rust-blender-mcp"
license=('Apache-2.0')
depends=('libgcc')
optdepends=('blender: Blender 4.2 or newer, which hosts the bridge')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
install="${pkgname}.install"
# Upstream ships both binaries already stripped; makepkg's own strip pass would
# rewrite the ELF containers and no longer match the released bytes.
options=('!strip' '!debug')

_target="${CARCH}-unknown-linux-gnu"

source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('94f1b2a368b664892eded482946bed8378cc139b7d6d2031257226892f656cae')

source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('936cb59c4ae2fff9be980b65310c11db31a63a6425c97bf83d85b53a0f3827e9')

latestver() {
  curl -fsSL "https://api.github.com/repos/EL4CTEO/rust-blender-mcp/releases/latest" |
    sed -nE 's/.*"tag_name": *"v?([0-9][^"]*)".*/\1/p'
}

check() {
  cd "${srcdir}/${_pkgname}-${_target}"

  printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"pkgbuild","version":"1"}}}' |
    timeout 30 ./rust-blender-mcp serve >"${srcdir}/handshake.json" ||
    { echo "error: the MCP server did not answer an initialize request" >&2; exit 1; }
  grep -q '"name":"rust-blender-mcp"' "${srcdir}/handshake.json" ||
    { echo "error: the MCP server answered without reporting its server name" >&2; exit 1; }

  ./rust-blender-mcp install --zip "${srcdir}/extension.zip" >/dev/null ||
    { echo "error: building the Blender extension from the released bridge failed" >&2; exit 1; }
  bsdtar -xOf "${srcdir}/extension.zip" bmcp_bridge.so | cmp -s - libbmcp_bridge.so ||
    { echo "error: the extension embedded a bridge that differs from the released libbmcp_bridge.so" >&2; exit 1; }
}

package() {
  cd "${srcdir}/${_pkgname}-${_target}"

  # The server loads the bridge from its own resolved directory and downloads it
  # from GitHub when it is absent, so the pair must ship side by side.
  install -Dm755 rust-blender-mcp "${pkgdir}/usr/lib/${_pkgname}/rust-blender-mcp"
  install -Dm755 libbmcp_bridge.so "${pkgdir}/usr/lib/${_pkgname}/libbmcp_bridge.so"
  install -d "${pkgdir}/usr/bin"
  ln -s "/usr/lib/${_pkgname}/rust-blender-mcp" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
