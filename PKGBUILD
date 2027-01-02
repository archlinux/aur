# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pi-go-bin
pkgver=0.6.2
pkgrel=1
pkgdesc="Go implementation of the pi coding agent"
arch=('x86_64' 'aarch64')
url="https://github.com/dimetron/pi-go"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pi-go_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pi-go_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('24cc51cdeca9482b15fa2bffaebf4af90707ba32e38343e8cf4723e5ee179022')
sha256sums_aarch64=('4c221ae09533856acc8ead16f4646b6692b88b7127a05a414ebfd2e09ddc4190')

package() {
  install -Dm755 "pi" "${pkgdir}/usr/bin/pi-go"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
