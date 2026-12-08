# Maintainer: agony <27015 at riseup dot net>

pkgname=mcp-grafana-bin
pkgver=2.6.0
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
sha256sums_x86_64=('08c3bacc3e2ad38bc2f14400caac06b5dfe52d855f3420120bf35863e0cadda2')
sha256sums_aarch64=('dba7a1333e1dfbc74e8660cecbb2e1bd4121f15b56825e58dfe3f7d1430cd92a')

package() {
  install -Dm755 mcp-grafana -t "${pkgdir}/usr/bin"
}
