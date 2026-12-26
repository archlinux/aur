# Maintainer: Yakov Till <yakov.till@gmail.com>

# Upstream's CLI is named `flex`, which collides with core/flex (the lexical
# analyzer generator), so the CLI is installed as `flex-decompiler`.
pkgname=flex-decompiler-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Static binary decompiler written in Blood (CLI and MCP server)"
arch=('x86_64' 'aarch64')
url="https://azgdo.github.io/flex/"
# Upstream grants no license for its own code and ships no license file; the
# README's "(MIT)" describes fast-decomp, which this started as a rewrite of.
# With no grant, the terms are proprietary by default and no text exists to install.
license=('LicenseRef-proprietary')
depends=('glibc')
optdepends=('gdb: gdbserver backend for flex-mcp live debugging')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
# Both binaries are already stripped upstream; !strip keeps the packaged bytes
# identical to the checksums in upstream's SHA256SUMS.txt.
options=('!strip' '!debug')

source_x86_64=("flex-${pkgver}-linux-x86_64.tar.gz::${url}/releases/download/v${pkgver}/flex-v${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('3d5b5d91b8028775717ff6c60f75926a094fd9fffc187b878d3915911c75274e')
source_aarch64=("flex-${pkgver}-linux-aarch64.tar.gz::${url}/releases/download/v${pkgver}/flex-v${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('3f28d33fb975347987d00fb75547b321d11b66389adfe6b369cae656736fca19')

# The release archive's directory spells the ARM build `arm64`; Arch calls it aarch64.
case "${CARCH}" in
    x86_64)  _release_dir="flex-v${pkgver}-linux-x86_64" ;;
    aarch64) _release_dir="flex-v${pkgver}-linux-arm64" ;;
esac

latestver() {
    gh api repos/AZGDO/flex/releases/latest --jq '.tag_name' | sed -E 's/^v//'
}

check() {
    local _cli="${srcdir}/${_release_dir}/flex" _mcp="${srcdir}/${_release_dir}/flex-mcp"

    # Upstream hardcodes its --version strings and does not keep them in
    # lockstep with the release tag, so only the program names are asserted.
    [[ "$("$_cli" --version)" == "flex "* ]] ||
        { echo "error: flex --version printed '$("$_cli" --version)'" >&2; return 1; }
    [[ "$("$_mcp" --version)" == "flex-mcp "* ]] ||
        { echo "error: flex-mcp --version printed '$("$_mcp" --version)'" >&2; return 1; }

    # Self-analysis proves the ELF loader and function discovery work on this host.
    local _info
    _info=$("$_cli" info "$_cli") ||
        { echo "error: flex info could not analyze its own binary" >&2; return 1; }
    grep -q '^functions ' <<<"$_info" ||
        { echo "error: flex info reported no functions for its own binary" >&2; return 1; }

    # A real MCP initialize round-trip proves the server speaks JSON-RPC.
    local _reply
    _reply=$(printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"check","version":"1"}}}' | "$_mcp") ||
        { echo "error: flex-mcp initialize failed" >&2; return 1; }
    grep -qF '"serverInfo":{"name":"flex"' <<<"$_reply" ||
        { echo "error: flex-mcp initialize returned no serverInfo named flex" >&2; return 1; }
}

package() {
    cd "${_release_dir}"

    # The archive's flex.desktop launches flex-gui, which prebuilt releases do
    # not ship for Linux, so no desktop entry or icons are installed. Its
    # flex-tui binary was removed from the upstream tree after v0.2.0.
    install -Dm755 flex "${pkgdir}/usr/bin/flex-decompiler"
    install -Dm755 flex-mcp "${pkgdir}/usr/bin/flex-mcp"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
