# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=machinist-bin
pkgver=0.6.0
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
sha256sums_x86_64=('7c737c56e9d1ae22642e10a0f4cf678374a5a61853277dbd6f445fa9e42ead04')
sha256sums_aarch64=('5babd2c66e09aa079f52e25cba283304dbd208015e76a1f136cab15ecdd95e6e')

package() {
  install -Dm755 "machinist" "${pkgdir}/usr/bin/machinist"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
