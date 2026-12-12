# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=bonedry
pkgver=0.2.0
pkgrel=1
pkgdesc="Pure-Rust headless 3D and 2D rigging, cloth and kinematics engine, CLI and MCP server"
arch=('x86_64' 'aarch64')
url="https://github.com/wrong-nebula/bonedry"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('232aa9e717c4e767f199021a7cb0c257b7ecfd3cdf1479be718df99b53f2ab8b')

_repo=wrong-nebula/bonedry

# Upstream cuts no GitHub releases, so the newest version is the newest tag.
latestver() {
    gh api --paginate "repos/${_repo}/tags" --jq '.[].name' |
        sed -nE 's/^v([0-9]+(\.[0-9]+)*)$/\1/p' | sort -V | tail -1
}

prepare() {
    cd "${pkgname}-${pkgver}"
    cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

# The workspace declares no default-members and lists the Godot, Unity, Unreal, USD and
# robotics integrations as members too, so a bare build would compile every host cdylib.
# -p bonedry-cli is the CLI alone; its MCP server is the `bonedry mcp` subcommand.
build() {
    cd "${pkgname}-${pkgver}"
    cargo build --release --frozen -p bonedry-cli
}

check() {
    cd "${pkgname}-${pkgver}"

    ./target/release/bonedry eval --strict --out "${srcdir}/smoke.glb" examples/four_bar.bd ||
        exit 1
    [[ -s ${srcdir}/smoke.glb ]] ||
        { printf 'error: eval produced no mesh\n' >&2; exit 1; }

    {
        printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"check","version":"0"}}}'
        printf '%s\n' '{"jsonrpc":"2.0","method":"notifications/initialized"}'
        printf '%s\n' '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
    } | ./target/release/bonedry mcp >"${srcdir}/mcp.json" ||
        { printf 'error: bonedry mcp exited non-zero\n' >&2; exit 1; }
    grep -q '"tools":\[' "${srcdir}/mcp.json" ||
        { printf 'error: bonedry mcp did not answer tools/list\n' >&2; exit 1; }
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm755 target/release/bonedry "${pkgdir}/usr/bin/bonedry"
    install -Dm644 SKILL.md "${pkgdir}/usr/share/bonedry/SKILL.md"
    install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/bonedry/LICENSE-MIT"
}
