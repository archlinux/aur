# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=simple-proxy-bin
pkgver=1.5.0
pkgrel=1
pkgdesc="Simple self-contained HTTP and HTTPS proxy"
arch=('x86_64' 'aarch64')
url="https://github.com/jthomperoo/simple-proxy"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/simple-proxy_linux_amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/simple-proxy_linux_arm64.zip")
sha256sums_x86_64=('f7a9b6a61e190a4f0d53745a81bbe97b491ee7565e4d014a06beb527bf6de2e1')
sha256sums_aarch64=('9010d932d8fc596f6b05e027e06793752bda3c4475891e577de6b629c2701615')

package() {
  install -Dm755 "simple-proxy" "${pkgdir}/usr/bin/simple-proxy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
