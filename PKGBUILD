# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=netpulse-bin
pkgver=2.57.0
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
sha256sums_x86_64=('defc5c62e15156e71e00d1daaa4a6d425d62814b5391f5e83d8b7c07c4ae0e14')
sha256sums_aarch64=('520810976a1f637dfd4b1e733b346fd152f55f5d53f9cebbd1295acca089ce77')

package() {
  install -Dm755 "netpulse" "${pkgdir}/usr/bin/netpulse"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
