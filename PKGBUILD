# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cooldeck-bin
pkgver=0.6.2
pkgrel=1
pkgdesc="Keyboard-first terminal dashboard for Coolify deployments and live logs"
arch=('x86_64' 'aarch64')
url="https://github.com/resetnak/cooldeck"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cooldeck_${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cooldeck_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('3fec9d6baf5ea5aed5af2c75219fa0fba6a419e414e3ceea25c2c68c02c130a0')
sha256sums_aarch64=('6c90aeacb37acac53c32f70ca3d413acc424ec9d9c2d51d2830a19277fc5813c')

package() {
  install -Dm755 "cooldeck" "${pkgdir}/usr/bin/cooldeck"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
