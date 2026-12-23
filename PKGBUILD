# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=homebutler-bin
pkgver=1.17.0
pkgrel=1
pkgdesc="Tells you what changed on your server, only what is worth telling"
arch=('x86_64' 'aarch64')
url="https://github.com/Higangssh/homebutler"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/homebutler_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/homebutler_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('e1f9218e9fdee52a0c5b41eda550f19b25ebb2f30bfae8495f88b914e62eab62')
sha256sums_aarch64=('fe3696a1a3273cc903b6d51f518e705e717e970abd08242443be926e4d0dab19')

package() {
  install -Dm755 "homebutler" "${pkgdir}/usr/bin/homebutler"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
