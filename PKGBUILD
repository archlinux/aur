# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=caido-mcp-server-bin
pkgver=4.8.0
pkgrel=1
pkgdesc="MCP server for interacting with the Caido web proxy"
arch=('x86_64' 'aarch64')
url="https://github.com/c0tton-fluff/caido-mcp-server"
license=('MIT')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
optdepends=('caido-cli: headless local Caido instance for the MCP server'
            'xdg-utils: opens the browser automatically when running "caido-mcp-server login"')
# caido-desktop is x86_64-only on AUR, although upstream also publishes an aarch64 AppImage.
optdepends_x86_64=('caido-desktop: local Caido instance for the MCP server')
install="${pkgname}.install"
# The release binaries are already stripped; stripping them again only rewrites
# the ELF container and breaks the match with upstream's published SHA256SUMS.
options=('!strip' '!debug')

source=("LICENSE::${url}/raw/v${pkgver}/LICENSE")
sha256sums=('db89d0093a4aa469265daa9bf217322a621b9955139b0a133ca828f076274f41')
sha256sums_x86_64=('3ada8154fbeba24b78f8ccc7fe78150363e843474961daf28880cca8252e2e6f')
sha256sums_aarch64=('dcb2cc1bee077ee5db8e0fd5e8d79b7a1a973f02bfc0ce35633b6016a7a00d8d')

# The $pkgver in each alias is makepkg's local cache key for the download, so a
# version bump cannot pick up the previous release's binary from a warm cache.
source_x86_64=("caido-mcp-server-${pkgver}-linux-amd64::${url}/releases/download/v${pkgver}/caido-mcp-server-linux-amd64")

source_aarch64=("caido-mcp-server-${pkgver}-linux-arm64::${url}/releases/download/v${pkgver}/caido-mcp-server-linux-arm64")

case "${CARCH}" in
    x86_64)  _asset="caido-mcp-server-${pkgver}-linux-amd64" ;;
    aarch64) _asset="caido-mcp-server-${pkgver}-linux-arm64" ;;
esac

package() {
    install -Dm755 "${srcdir}/${_asset}" "${pkgdir}/usr/bin/${pkgname%-bin}"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

check() {
    chmod 755 "${srcdir}/${_asset}"
    "${srcdir}/${_asset}" --version | grep -qF "v${pkgver}"
}

latestver() {
    gh api --paginate "repos/c0tton-fluff/caido-mcp-server/tags" --jq '.[].name' |
        sed -nE 's/^v([0-9]+(\.[0-9]+)*)$/\1/p' | sort -V | tail -1
}
