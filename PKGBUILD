# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=provenant-bin
pkgver=1.0.19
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
sha256sums_x86_64=('7ff0fffe1d3560be33856c13fba9286b8a2fdaf70b56761b0b3a69cc1edcba6d')
sha256sums_aarch64=('0777062cae05ba547a680d69981aac361c5bb14c8f41eedbfe58f085decd4e25')

package() {
  install -Dm755 "provenant" "${pkgdir}/usr/bin/provenant"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
