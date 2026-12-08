# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=alita_robot-bin
pkgver=2.33.0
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
sha256sums_x86_64=('3969121ec21629de91c7064ee7366a84dc2ab50b0359f6141472518aea117011')
sha256sums_aarch64=('59c15244361002c121ad5ae197b091f495060f96210ddb80021f6ea0fed4e0ca')

package() {
  install -Dm755 "alita_robot" "${pkgdir}/usr/bin/alita_robot"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
