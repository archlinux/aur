# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pantau-bin
pkgver=0.32.2
pkgrel=1
pkgdesc="Agentless Linux server monitoring and management over SSH"
arch=('x86_64' 'aarch64')
url="https://github.com/herliansyah/pantau"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/herliansyah/pantau/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pantau-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pantau-v${pkgver}-linux-arm64.tar.gz")
sha256sums=('99efa623defb8f124ebc522dcbb255c17b43382dee9de0497c69f9ace49504d1')
sha256sums_x86_64=('2947f2a89bd344325d1f631934abaf1d475552c701e1d0124d991e47799223e9')
sha256sums_aarch64=('d7e686f03990cd7d64747d915c1343f5b61018705d8d0f964f24ef28f1f44f76')

package() {
  install -Dm755 "pantau" "${pkgdir}/usr/bin/pantau"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
