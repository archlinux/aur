# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=leaker-bin
pkgver=1.9.3
pkgrel=1
pkgdesc="Passive leak enumeration tool"
arch=('x86_64' 'aarch64')
url="https://github.com/vflame6/leaker"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/leaker_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/leaker_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('4c3b69297989f8d8738508f805ad8b72cd25fb572ccbd2ff9570e672cf13e325')
sha256sums_aarch64=('43dccee03557eca092180bee3be7deba457151da2556a09b74f7eb9fb9cb9044')

package() {
  install -Dm755 "leaker" "${pkgdir}/usr/bin/leaker"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
