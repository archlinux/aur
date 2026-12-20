# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=maple-bin
pkgver=3.4.13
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
sha256sums_x86_64=('61753e0fea6a4c1e610cc1f55f31eecb4264d7a8460e21204a8f153be5560145')
sha256sums_aarch64=('f5b84519ff90705da911019ad18aa2150d10a400d60028496c73518e7bbdaa72')

package() {
  install -Dm755 "maple-proxy" "${pkgdir}/usr/bin/maple-proxy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
