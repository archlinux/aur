# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pi-go-bin
pkgver=0.4.7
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
sha256sums_x86_64=('ea32f351bedf49d56b3094b5450d5cca07e6d1952de9092851b061e0aaca73b7')
sha256sums_aarch64=('069890e6a99bb0a3a1696b08793224859f3efd8ac42f1735ee87a8e17360a061')

package() {
  install -Dm755 "pi" "${pkgdir}/usr/bin/pi-go"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
