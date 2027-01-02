# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=netpulse-bin
pkgver=2.64.0
pkgrel=1
pkgdesc="Real-time dashboard for monitoring OpenWrt and GL.iNet home networks"
arch=('x86_64' 'aarch64')
url="https://github.com/gnacho/netpulse"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/netpulse_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/netpulse_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('9edc52fdc33a8a94d11b3a9b13280507f20dae3aeae707f9b445aa0c324a56bb')
sha256sums_aarch64=('82cd3fa00cc45b32a7126526340f3c5a572a95d179b5442f8e18cfc3589e125e')

package() {
  install -Dm755 "netpulse" "${pkgdir}/usr/bin/netpulse"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
