# Maintainer: agony <27015 at riseup dot net>

pkgname=mcp-grafana-bin
pkgver=2.7.0
pkgrel=1
pkgdesc='MCP server for Grafana (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/grafana/mcp-grafana'
license=('Apache-2.0')
provides=("mcp-grafana=${pkgver}")
conflicts=('mcp-grafana')
install=mcp-grafana.install
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("mcp-grafana-${pkgver}-x86_64.tar.gz::${_release}/mcp-grafana_Linux_x86_64.tar.gz")
source_aarch64=("mcp-grafana-${pkgver}-aarch64.tar.gz::${_release}/mcp-grafana_Linux_arm64.tar.gz")
sha256sums_x86_64=('7effe16905cfae78590bea387109fe26cfc0a1d03e79ad2dd260f8b1f0ab9025')
sha256sums_aarch64=('2a5032d79419fd6fd5d84a3ebd3c83400ebc6da6dd5d0ba95ca060b0f22b67b4')

package() {
  install -Dm755 mcp-grafana -t "${pkgdir}/usr/bin"
}
