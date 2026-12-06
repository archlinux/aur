# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=rust-blender-mcp
pkgver=0.2.3
pkgrel=1
pkgdesc="MCP server for Blender, with 26 typed tools over a native in-Blender bridge"
arch=('x86_64' 'aarch64')
url="https://github.com/EL4CTEO/rust-blender-mcp"
license=('Apache-2.0')
depends=('libgcc')
makedepends=('rust')
optdepends=('blender: Blender 4.2 or newer, which hosts the bridge')
conflicts=('rust-blender-mcp-bin')
install="${pkgname}.install"
# makepkg's lto adds -flto to CFLAGS, and ring compiles its C sources through
# cc, so rust-lld meets ELF objects whose code sits in .gnu.lto_* sections it
# cannot read and every ring_core_* symbol comes out undefined at the final
# link. The Rust code keeps Cargo.toml's own thin LTO either way.
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('360016f5973496e884e426a88157284ba37c5f2065fc453ebf5612dc086835ed')

latestver() {
  curl -fsSL "https://api.github.com/repos/EL4CTEO/rust-blender-mcp/releases/latest" |
    sed -nE 's/.*"tag_name": *"v?([0-9][^"]*)".*/\1/p'
}

prepare() {
  cd "${pkgname}-${pkgver}"
  cargo fetch --locked
}

build() {
  cd "${pkgname}-${pkgver}"
  cargo build --release --locked -p rust-blender-mcp -p bmcp-bridge
}

check() {
  cd "${pkgname}-${pkgver}"

  cargo test --release --locked --workspace ||
    { echo "error: the upstream test suite failed" >&2; exit 1; }

  printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"pkgbuild","version":"1"}}}' |
    timeout 30 ./target/release/rust-blender-mcp serve >"${srcdir}/handshake.json" ||
    { echo "error: the MCP server did not answer an initialize request" >&2; exit 1; }
  grep -q '"name":"rust-blender-mcp"' "${srcdir}/handshake.json" ||
    { echo "error: the MCP server answered without reporting its server name" >&2; exit 1; }

  ./target/release/rust-blender-mcp install --zip "${srcdir}/extension.zip" >/dev/null ||
    { echo "error: building the Blender extension from the built bridge failed" >&2; exit 1; }
  bsdtar -xOf "${srcdir}/extension.zip" bmcp_bridge.so | cmp -s - target/release/libbmcp_bridge.so ||
    { echo "error: the extension embedded a bridge that differs from the built libbmcp_bridge.so" >&2; exit 1; }
}

package() {
  cd "${pkgname}-${pkgver}"

  # The server loads the bridge from its own resolved directory and downloads it
  # from GitHub when it is absent, so the pair must ship side by side.
  install -Dm755 target/release/rust-blender-mcp "${pkgdir}/usr/lib/${pkgname}/rust-blender-mcp"
  install -Dm755 target/release/libbmcp_bridge.so "${pkgdir}/usr/lib/${pkgname}/libbmcp_bridge.so"
  install -d "${pkgdir}/usr/bin"
  ln -s "/usr/lib/${pkgname}/rust-blender-mcp" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
