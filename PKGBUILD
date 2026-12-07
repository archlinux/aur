# Maintainer: Guru <anjanaya@gmail.com>
pkgname=forgejo-mcp-bin
pkgver=3.7.0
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
sha256sums_x86_64=('d7ea86d972afd915ffc5318fe41984871a8f5a9d6b14ad1a381d3e9972f174b2')
sha256sums_aarch64=('7913d67b5d7b84857992d5e8e13fbf7da3e5c8a13395cf793499465f627f516b')

package() {
    local _arch=amd64
    [[ ${CARCH} == aarch64 ]] && _arch=arm64
    cd "forgejo-mcp_${pkgver}_linux_${_arch}"
    install -Dm755 forgejo-mcp "${pkgdir}/usr/bin/forgejo-mcp"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
