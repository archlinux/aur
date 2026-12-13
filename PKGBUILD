# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=alita_robot-bin
pkgver=2.33.1
pkgrel=1
pkgdesc="Telegram group management bot"
arch=('x86_64' 'aarch64')
url="https://github.com/Divkix/Alita_Robot"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/alita_robot_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/alita_robot_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('a784ee2c50c3edf2a1752f2d5e2428b2ee3e26c03e93d0c4abcabb682a08b3ca')
sha256sums_aarch64=('e5bc690130faa298880aada7e780d4753a6fefaf2def2b33fe32efa48cb158ed')

package() {
  install -Dm755 "alita_robot" "${pkgdir}/usr/bin/alita_robot"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
