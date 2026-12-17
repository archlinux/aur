# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pi-go-bin
pkgver=0.4.8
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
sha256sums_x86_64=('7698969f9c761b465012b34d938e5089d5419ef759d782cf71c928baa9b526c6')
sha256sums_aarch64=('44d825ba09d66332aabc9154f12e55831e8097935795afcd5738c81c9ba21732')

package() {
  install -Dm755 "pi" "${pkgdir}/usr/bin/pi-go"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
