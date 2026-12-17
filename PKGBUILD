# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=supergateway-bin
pkgver=4.5.0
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
sha256sums_x86_64=('c15be90f32567a8b203c44122112e945d51728032dcba7a40f503d6fcbdc6a83')
sha256sums_aarch64=('007c7c54f18e5bb938b03b345a7942e496b4149ae3f958acf4747e8c0d1dc7af')

package() {
  install -Dm755 "supergateway" "${pkgdir}/usr/bin/supergateway"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
