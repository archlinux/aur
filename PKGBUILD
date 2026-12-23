# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=provenant-bin
pkgver=1.0.20
pkgrel=1
pkgdesc="Scan for licenses, copyrights, package metadata and SBOM data"
arch=('x86_64' 'aarch64')
url="https://github.com/getprovenant/provenant"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/provenant-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/provenant-linux-aarch64.tar.gz")
sha256sums_x86_64=('eb2ec434904c1103441a32e711520eb131d6fda63da9fa144a587f1e88f61e18')
sha256sums_aarch64=('cb1e522dacf65c300adf1e19e76ee90125707686c4bbed6e5638cf566e146ad1')

package() {
  install -Dm755 "provenant" "${pkgdir}/usr/bin/provenant"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
