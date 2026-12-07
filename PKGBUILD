# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=sculta
pkgver=0.4.6
pkgrel=1
pkgdesc="Pure-Rust headless 3D polyhedral modeling engine, CLI and MCP server for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/wrong-nebula/sculta"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc')
makedepends=('cargo')
conflicts=('sculta-bin')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('66a0a325c7e7391ad8e2dfd92cc96bfec973f6e72e68e56cc74ff317089afb79')

# The project was named Forma until after the v0.4.6 tag, so this release builds
# `forma` and `forma-mcp` while the project and its commands are Sculta. Both names
# are accepted here so the release that completes the rename needs only a version
# bump.
_repo=wrong-nebula/sculta

latestver() {
    gh api "repos/${_repo}/releases/latest" --jq '.tag_name' | sed -E 's/^v//'
}

_cargo_bin() {
    local name
    for name in "$@"; do
        if [[ -x "target/release/${name}" ]]; then
            printf '%s\n' "target/release/${name}"
            return 0
        fi
    done
    printf 'error: none of %s was built\n' "$*" >&2
    return 1
}

prepare() {
    cd "${pkgname}-${pkgver}"
    cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
    cd "${pkgname}-${pkgver}"
    cargo build --release --frozen
}

check() {
    cd "${pkgname}-${pkgver}"
    local cli mcp
    cli=$(_cargo_bin sculta forma) || exit 1
    mcp=$(_cargo_bin sculta-mcp forma-mcp) || exit 1

    printf 'flange = box(4, 2, 0.4)\n  | cut(cyl(0.5, 1))\n' >"${srcdir}/smoke.sculta"
    "${cli}" eval --strict \
        --out "${srcdir}/smoke.glb" \
        --render "${srcdir}/smoke.png" \
        --draw "${srcdir}/smoke.svg" \
        "${srcdir}/smoke.sculta" || exit 1
    [[ -s ${srcdir}/smoke.glb && -s ${srcdir}/smoke.png && -s ${srcdir}/smoke.svg ]] ||
        { printf 'error: eval produced no output\n' >&2; exit 1; }

    {
        printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"check","version":"0"}}}'
        printf '%s\n' '{"jsonrpc":"2.0","method":"notifications/initialized"}'
        printf '%s\n' '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
    } | "${mcp}" | grep -q '"tools":\[' ||
        { printf 'error: sculta-mcp did not answer tools/list\n' >&2; exit 1; }
}

package() {
    cd "${pkgname}-${pkgver}"
    local cli mcp
    cli=$(_cargo_bin sculta forma) || exit 1
    mcp=$(_cargo_bin sculta-mcp forma-mcp) || exit 1

    install -Dm755 "${cli}" "${pkgdir}/usr/bin/sculta"
    install -Dm755 "${mcp}" "${pkgdir}/usr/bin/sculta-mcp"
    install -Dm644 SKILL.md "${pkgdir}/usr/share/sculta/SKILL.md"
    install -Dm644 llms.txt "${pkgdir}/usr/share/sculta/llms.txt"
    install -d "${pkgdir}/usr/share/sculta/grammar"
    install -m644 grammar/*.gbnf "${pkgdir}/usr/share/sculta/grammar/"
}
