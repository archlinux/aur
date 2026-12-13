# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=noble-bin
pkgver=1.16.2
pkgrel=1
pkgdesc="A HUD terminal workspace with tabs and splits, git projects, system sensors and AI coding quota"
arch=('x86_64' 'aarch64')
url="https://github.com/MertSoylu/noble"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/noble-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/noble-linux-aarch64.tar.gz")
sha256sums_x86_64=('942d1465b95797d252ca1b2c1aa6482fc88b906d3beae35315cad5e3301f09c3')
sha256sums_aarch64=('d6aac5e393acf65bdb35365d750fef417ab1043603f0cebf509e732829ad038f')

package() {
  install -Dm755 "noble" "${pkgdir}/usr/bin/noble"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
