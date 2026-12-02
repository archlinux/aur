# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=supergateway-bin
pkgver=4.4.0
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
sha256sums_x86_64=('d0e5d0292e84c2ea3b4433a1f6a93e23455fd2bfc6ba1e6d872888a8a92ecca8')
sha256sums_aarch64=('78eeb8b6caae2a56fbcda33a15eed10ed4a34ade96cf43c40095bb1289215513')

package() {
  install -Dm755 "supergateway" "${pkgdir}/usr/bin/supergateway"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
