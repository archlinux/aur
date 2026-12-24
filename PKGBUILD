# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=caspian-bin
pkgver=0.3.1
pkgrel=1
pkgdesc="Anti-DPI Wi-Fi gateway"
arch=('x86_64' 'aarch64')
url="https://github.com/Iman/caspian"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Iman/caspian/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/caspian-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/caspian-linux-arm64")
sha256sums=('06b332e1fa559c005a0fc8099741d88beb63d2433548c23931d2c396ca41aa72')
sha256sums_x86_64=('c922ebc32d434ad40b2ada9903d2c6bf178e6b17f964b5e19b7f1785a5f8c1ad')
sha256sums_aarch64=('44250bc2195ca1e7f63e189b1c0978339626793f50e92e48d09b78605115eb38')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/caspian"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
