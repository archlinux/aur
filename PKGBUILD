# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pi-go-bin
pkgver=0.4.6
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
sha256sums_x86_64=('1891672db140b1e8bfaa140a74b069da8f303437545bc48e7c926980e5508c9e')
sha256sums_aarch64=('4b2c9530cafed04ccc2b1dc0e12c3cdd4589726d11bcc33c1b45c50ff0a88f03')

package() {
  install -Dm755 "pi" "${pkgdir}/usr/bin/pi-go"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
