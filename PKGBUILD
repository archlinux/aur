# Maintainer: Guru <anjanaya@gmail.com>
pkgname=forgejo-mcp-bin
pkgver=3.7.1
pkgrel=1
pkgdesc="MCP server for Forgejo integration with AI assistants like Claude, the binary package"
arch=('x86_64' 'aarch64')
url="https://git.b4mad.industries/agentic-forges/forgejo-mcp"
license=('MIT')
options=('!debug')
provides=('forgejo-mcp')
conflicts=('forgejo-mcp')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://git.b4mad.industries/agentic-forges/forgejo-mcp/releases/download/v${pkgver}/forgejo-mcp_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://git.b4mad.industries/agentic-forges/forgejo-mcp/releases/download/v${pkgver}/forgejo-mcp_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('3a0b0847a8cb5862a7800f1904c52ecb5429a5d89e9dedd1c0cfd80f1387217b')
sha256sums_aarch64=('1737b6b610d4e6b9d3ac90e802aec388b13f6f5c983cc5d07efaf471f5cd6e15')

package() {
    local _arch=amd64
    [[ ${CARCH} == aarch64 ]] && _arch=arm64
    cd "forgejo-mcp_${pkgver}_linux_${_arch}"
    install -Dm755 forgejo-mcp "${pkgdir}/usr/bin/forgejo-mcp"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
