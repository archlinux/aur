# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=clipen
pkgver=0.6.0
pkgrel=1
pkgdesc="Pure-Rust headless 2D NURBS, SVG and .ai vector CAD engine, CLI and MCP server"
arch=('x86_64' 'aarch64')
url="https://github.com/wrong-nebula/clipen"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
conflicts=('clipen-bin')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('76bfb97211ff44fa15eadccc1349e082e9727cafcc0c65d3cabf99700750b728')

_repo=wrong-nebula/clipen

latestver() {
    gh api "repos/${_repo}/releases/latest" --jq '.tag_name' | sed -E 's/^v//'
}

# Cargo.lock resolves to workspace crates only, so the build needs no network and
# --frozen cannot fail on a missing registry entry.
#
# The workspace declares no default-members, so a bare build also compiles the wasm
# cdylib for the host. -p clipen-cli is the same selection upstream's release job makes.
build() {
    cd "${pkgname}-${pkgver}"
    cargo build --release --frozen -p clipen-cli
}

check() {
    cd "${pkgname}-${pkgver}"
    local out="${srcdir}/smoke-out"

    mkdir -p "${out}"
    ./target/release/clipen eval --strict --out svg,png --out-dir "${out}" \
        -e 'artboard(w=100,h=100); r = rect(40,20,at=(10,10)) | stroke("#000", width=1)' ||
        exit 1
    [[ -s ${out}/output.svg && -s ${out}/preview.png ]] ||
        { printf 'error: eval produced no svg/png\n' >&2; exit 1; }

    {
        printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"check","version":"0"}}}'
        printf '%s\n' '{"jsonrpc":"2.0","method":"notifications/initialized"}'
        printf '%s\n' '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
    } | ./target/release/clipen mcp >"${srcdir}/mcp.json" ||
        { printf 'error: clipen mcp exited non-zero\n' >&2; exit 1; }
    grep -q '"tools":\[' "${srcdir}/mcp.json" ||
        { printf 'error: clipen mcp did not answer tools/list\n' >&2; exit 1; }
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm755 target/release/clipen "${pkgdir}/usr/bin/clipen"
    install -Dm644 SKILL.md "${pkgdir}/usr/share/clipen/SKILL.md"
    install -Dm644 llms.txt "${pkgdir}/usr/share/clipen/llms.txt"
    install -Dm644 grammar/clipen_pipe.gbnf "${pkgdir}/usr/share/clipen/grammar/clipen_pipe.gbnf"
    install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/clipen/LICENSE-MIT"
}
