# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pencode-bin
pkgver=0.4
pkgrel=1
pkgdesc="Complex payload encoder"
arch=('x86_64' 'aarch64')
url="https://github.com/ffuf/pencode"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pencode_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pencode_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('4dfb0abf240328389a0af95d0df2f2040e67717a466ac3a883539718ae534cac')
sha256sums_aarch64=('5d7f2aca2e97850eb6260ce8599dcc2cfd67607afc25beee061ccd0661f8411a')

package() {
  install -Dm755 "pencode" "${pkgdir}/usr/bin/pencode"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
