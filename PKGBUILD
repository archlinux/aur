# Maintainer: agony <27015 at riseup dot net>

pkgname=mcp-toolbox-bin
pkgver=1.20.0
pkgrel=1
pkgdesc='MCP server for databases (prebuilt)'
arch=('x86_64')
url='https://github.com/googleapis/mcp-toolbox'
license=('Apache-2.0')
depends=('glibc')
provides=("mcp-toolbox=${pkgver}")
conflicts=('mcp-toolbox')
source=("mcp-toolbox-${pkgver}::https://storage.googleapis.com/mcp-toolbox-for-databases/v${pkgver}/linux/amd64/toolbox")
sha256sums=('b4bd7d2499822ad0274dc1d5a5a69c9230c870885e2501ed5670d76bdb76e1a9')

package() {
  install -Dm755 "mcp-toolbox-${pkgver}" "${pkgdir}/usr/bin/mcp-toolbox"
}
