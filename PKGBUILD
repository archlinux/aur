# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=maple-bin
pkgver=3.4.12
pkgrel=1
pkgdesc="Local proxy for the Maple private AI chat service"
arch=('x86_64' 'aarch64')
url="https://github.com/MaplePrivacyLabs/Maple"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/MaplePrivacyLabs/Maple/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/maple-proxy-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/maple-proxy-linux-aarch64.tar.gz")
sha256sums=('076f3390f6342f51a64feadb9cd84d4ca41f56ebc6c2f9f1fe98fa255d853ad8')
sha256sums_x86_64=('ab2f4136cbc2ac3ed961ed354ab11fae22057911d48f69ab6df7205747a4abbe')
sha256sums_aarch64=('876542201a69e9ede632689ff48010efbf0828b2ba6ae3d7babf7584791916c2')

package() {
  install -Dm755 "maple-proxy" "${pkgdir}/usr/bin/maple-proxy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
