# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=jolteon
pkgver=0.1.0
pkgrel=1
pkgdesc="Pure-Rust headless CPU path tracer and real-time renderer, CLI and MCP server"
arch=('x86_64' 'aarch64')
url="https://github.com/wrong-nebula/jolteon"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
_repo=wrong-nebula/jolteon

# Upstream's only v0.1.0 tag marks its initial workspace snapshot rather than a release,
# and no GitHub release exists. Update _tag together with pkgver once a plain v<pkgver>
# tag is cut.
_tag="v${pkgver}-baseline"

# The tag predates the LICENSE file upstream added afterwards, so the MIT text is pinned
# to the commit that set the licence to MIT — matching the crate metadata at the tag.
_license_commit=380bb9ce9e4f503bdcd3ea03c9682e2165c5de2d

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz"
        "jolteon-LICENSE::https://raw.githubusercontent.com/${_repo}/${_license_commit}/LICENSE")
sha256sums=('247c99bb6e26393497b9258e198f7b09a1465e1e6d06b83f7b9f1821962bd13c'
            '12428919e338d23f0dfa77e90af23ea5bae3f275c00813d1e903967568218efb')

latestver() {
    gh api --paginate "repos/${_repo}/tags" --jq '.[].name' |
        sed -nE 's/^v([0-9]+(\.[0-9]+)*)(-baseline)?$/\1/p' | sort -V | tail -1
}

# The archive extracts to the tag name, not to pkgver, so it is renamed once here to keep
# every later phase on the usual ${pkgname}-${pkgver} path. The rm guards a rebuild over a
# directory left by an earlier run.
prepare() {
    cd "${srcdir}"
    rm -rf "${pkgname}-${pkgver}"
    mv "${pkgname}-${_tag#v}" "${pkgname}-${pkgver}"
}

# Cargo.lock resolves to workspace crates only, so the build needs no network and
# --frozen cannot fail on a missing registry entry.
#
# The GPU backend is an optional feature on jolteon-gpu and default-members excludes that
# crate, so this is the CPU renderer; Metal and Vulkan are not reachable from this build.
# default-members includes jolteon-cli, whose two binaries are built together.
build() {
    cd "${pkgname}-${pkgver}"
    cargo build --release --frozen
}

check() {
    cd "${pkgname}-${pkgver}"

    ./target/release/jolteon eval examples/studio_showcase_realtime.jolt \
        --out "${srcdir}/smoke.png" --strict || exit 1
    [[ -s ${srcdir}/smoke.png ]] ||
        { printf 'error: eval produced no render\n' >&2; exit 1; }

    {
        printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"check","version":"0"}}}'
        printf '%s\n' '{"jsonrpc":"2.0","method":"notifications/initialized"}'
        printf '%s\n' '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
    } | ./target/release/jolteon-mcp >"${srcdir}/mcp.json" ||
        { printf 'error: jolteon-mcp exited non-zero\n' >&2; exit 1; }
    grep -q '"tools":\[' "${srcdir}/mcp.json" ||
        { printf 'error: jolteon-mcp did not answer tools/list\n' >&2; exit 1; }
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm755 target/release/jolteon "${pkgdir}/usr/bin/jolteon"
    install -Dm755 target/release/jolteon-mcp "${pkgdir}/usr/bin/jolteon-mcp"
    install -Dm644 "${srcdir}/jolteon-LICENSE" "${pkgdir}/usr/share/licenses/jolteon/LICENSE"
}
