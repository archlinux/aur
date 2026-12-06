# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=shell-now-bin
pkgver=0.1.2
pkgrel=1
pkgdesc="Share a terminal session in the browser"
arch=('x86_64' 'aarch64')
url="https://github.com/strrl/shell-now"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/shell-now_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/shell-now_Linux_arm64.tar.gz")
sha256sums_x86_64=('110b1ea9c3a8d542532bfb2eab9422d4fd006f55cfc16122c9b041ce0ac12627')
sha256sums_aarch64=('1f5930620db3ad5ff1ddbc2a2af4a95b945fc7ac46b70e45f4e9260fc31cff58')

package() {
  install -Dm755 "shell-now" "${pkgdir}/usr/bin/shell-now"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
