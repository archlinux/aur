# Maintainer: agony <27015 at riseup dot net>

pkgname=neo4j-mcp-bin
pkgver=2.2.0
pkgrel=1
pkgdesc='Neo4j official MCP server (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/neo4j/mcp'
license=('GPL-3.0-only')
provides=("neo4j-mcp=${pkgver}")
conflicts=('neo4j-mcp')
install=neo4j-mcp.install
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("neo4j-mcp-${pkgver}-x86_64.tar.gz::${_release}/neo4j-mcp_Linux_x86_64.tar.gz")
source_aarch64=("neo4j-mcp-${pkgver}-aarch64.tar.gz::${_release}/neo4j-mcp_Linux_arm64.tar.gz")
sha256sums_x86_64=('ab25f4cb7b261defb4df062c0db1e2ec1c8b47465ec7550f5060b567a55b27b8')
sha256sums_aarch64=('cc1f32e21585ff6664fd98119a5753338a5e36ad456d4559c4e0ecbf1e2936d1')

package() {
  install -Dm755 neo4j-mcp -t "${pkgdir}/usr/bin"
}
