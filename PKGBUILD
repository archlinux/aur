# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=obituary-bin
pkgver=2.6.0
pkgrel=1
pkgdesc="Trash bin and lifespan guard for files deleted by AI coding agents (FileTomb)"
arch=('x86_64' 'aarch64')
url="https://github.com/woodfishhhh/obituary"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/obituary_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/obituary_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('1aefa61a9c83ff9d7e19bd933ac2d56039b1f96bec63ff6ae9b27e2a463d9b87')
sha256sums_aarch64=('d6493847b02e67125630181ac0dcd0d806815e752c01205900d1b39b05227481')

package() {
  install -Dm755 "obitd" "${pkgdir}/usr/bin/obitd"
  install -Dm755 "obit" "${pkgdir}/usr/bin/obit"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
