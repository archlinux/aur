# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cocoon-bin
pkgver=0.8.5
pkgrel=1
pkgdesc="Lightweight microVM engine built on Cloud Hypervisor"
arch=('x86_64' 'aarch64')
url="https://github.com/cocoonstack/cocoon"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cocoon_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cocoon_Linux_arm64.tar.gz")
sha256sums_x86_64=('b119868104057f74e67988fabdfc8d517c405673f26d98a6cfb238dd5fad5773')
sha256sums_aarch64=('2123c574329a0f50436a2be42686dc99084da9c87bd144294383f553aedf8276')

package() {
  install -Dm755 "cocoon" "${pkgdir}/usr/bin/cocoon"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
