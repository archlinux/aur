# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=supergateway-bin
pkgver=4.3.1
pkgrel=1
pkgdesc="Run MCP stdio servers over HTTP streamable, SSE and SSE over stdio"
arch=('x86_64' 'aarch64')
url="https://github.com/supercorp-ai/supergateway"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/supergateway-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/supergateway-linux-arm64.tar.gz")
sha256sums_x86_64=('96a7820652a66f7223cede076047f8474c41e602b53acf12c7e186dea0f13931')
sha256sums_aarch64=('55a779c9c050b8f5da6cae62f01de5e5e6a2228a9f5a633d5b97f04e09af5a21')

package() {
  install -Dm755 "supergateway" "${pkgdir}/usr/bin/supergateway"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
