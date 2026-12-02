# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sockudo-bin
pkgver=5.3.0
pkgrel=1
pkgdesc="Fast Pusher-compatible WebSocket server"
arch=('x86_64' 'aarch64')
url="https://github.com/sockudo/sockudo"
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/sockudo/sockudo/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tgz::${_dl}/sockudo-v${pkgver}-x86_64-unknown-linux-gnu.tgz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tgz::${_dl}/sockudo-v${pkgver}-aarch64-unknown-linux-gnu.tgz")
sha256sums=('45fbb4f517d9620757e1dbd9c3398556ddb07c5607f3b0ca86f472f3ce83f0eb')
sha256sums_x86_64=('cf815ea065659b352f09532a8e4049cda19089202a8ff7ae996558d7d965e9e5')
sha256sums_aarch64=('7158a41b9401974e4e21977a1b30a1d3535128bee66298793344ad0011a17aec')

package() {
  install -Dm755 "sockudo" "${pkgdir}/usr/bin/sockudo"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
