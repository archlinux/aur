# Maintainer: agony <27015 at riseup dot net>

pkgname=mcp-grafana-bin
pkgver=2.5.0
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
sha256sums_x86_64=('2bea698df95be43c5e2210db3f4d085e71a1a4446f3482cbe67e0bc5cc6b1af6')
sha256sums_aarch64=('2a511da7c2dd27ee734b4d65aae86b13551dbbdc2507554575cc6a4b8fe0643c')

package() {
  install -Dm755 mcp-grafana -t "${pkgdir}/usr/bin"
}
