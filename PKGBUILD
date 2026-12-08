# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=hullyeah
pkgver=0.4.0
pkgrel=1
pkgdesc="Pure-Rust headless 3D mesh conditioner, CLI and MCP server for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/wrong-nebula/hullyeah"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
conflicts=('hullyeah-bin')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('423284962165e1f52c2f0f2b76c2f26b183ef5be07673fcaaeebf3c59aec1620')

_repo=wrong-nebula/hullyeah

latestver() {
    gh api "repos/${_repo}/releases/latest" --jq '.tag_name' | sed -E 's/^v//'
}

# Cargo.lock resolves to workspace crates only, so the build needs no network and
# --frozen cannot fail on a missing registry entry.
#
# default-members lists the CLI and MCP crates, so a plain workspace build produces
# both binaries and skips the wasm cdylib.
build() {
    cd "${pkgname}-${pkgver}"
    cargo build --release --frozen
}

check() {
    cd "${pkgname}-${pkgver}"

    ./target/release/hullyeah eval --strict --glb "${srcdir}/smoke.glb" \
        -e 'arch = scan_fixture("arch", subdiv=4, noise=0.004, holes=2, floaters=2)
  | weld() | fix_normals() | fill_holes(max_edges=64)
  | decimate(tris=400) | uv_pack() | decompose(max_hulls=4)' || exit 1
    [[ -s ${srcdir}/smoke.glb ]] ||
        { printf 'error: eval produced no mesh\n' >&2; exit 1; }

    {
        printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"check","version":"0"}}}'
        printf '%s\n' '{"jsonrpc":"2.0","method":"notifications/initialized"}'
        printf '%s\n' '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
    } | ./target/release/hullyeah-mcp >"${srcdir}/mcp.json" ||
        { printf 'error: hullyeah-mcp exited non-zero\n' >&2; exit 1; }
    grep -q '"tools":\[' "${srcdir}/mcp.json" ||
        { printf 'error: hullyeah-mcp did not answer tools/list\n' >&2; exit 1; }
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm755 target/release/hullyeah "${pkgdir}/usr/bin/hullyeah"
    install -Dm755 target/release/hullyeah-mcp "${pkgdir}/usr/bin/hullyeah-mcp"
    install -Dm644 SKILL.md "${pkgdir}/usr/share/hullyeah/SKILL.md"
    install -Dm644 llms.txt "${pkgdir}/usr/share/hullyeah/llms.txt"
    install -Dm644 grammar/hullyeah_pipe.gbnf "${pkgdir}/usr/share/hullyeah/grammar/hullyeah_pipe.gbnf"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/hullyeah/LICENSE"
}
