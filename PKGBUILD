# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=machinist-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Software factory infrastructure for AI coding workflows"
arch=('x86_64' 'aarch64')
url="https://github.com/owainlewis/machinist"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/machinist_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/machinist_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('49905de8b6ee7448904d46484c6ee501e7061a9524f634d78552bc29d0b2fdc0')
sha256sums_aarch64=('fc56ef10e597e32eed19e62ac7312d5f56ad86af61d9b446f80cf5d54ee6ebfb')

package() {
  install -Dm755 "machinist" "${pkgdir}/usr/bin/machinist"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
