# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=netpulse-bin
pkgver=2.60.0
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
sha256sums_x86_64=('9601e5e1a07aa60fa3f663e59687813d4028fa115b002e195ea9119ac048bb4a')
sha256sums_aarch64=('dd4d1aba83ba1296667893b7a0fc6c606e75c4fd845528137637bfa0a001e14e')

package() {
  install -Dm755 "netpulse" "${pkgdir}/usr/bin/netpulse"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
