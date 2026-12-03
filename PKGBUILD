# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bagel-bin
pkgver=0.7.2
pkgrel=1
pkgdesc="Inventory security-relevant metadata on developer workstations"
arch=('x86_64' 'aarch64')
url="https://github.com/boostsecurityio/bagel"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/bagel_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/bagel_Linux_arm64.tar.gz")
sha256sums_x86_64=('5c4dd9a6996307530eff45791ae2c2bc589c59e4a16384cecee7f4aef835726d')
sha256sums_aarch64=('db95af3d5f93192e196ab213d005ab24c084b6ac13eed4bd3d6d51a16b2a8dc6')

package() {
  install -Dm755 "bagel" "${pkgdir}/usr/bin/bagel"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
