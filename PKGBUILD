# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=onessh-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="SSH MCP server for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/Lynricsy/OneSSH"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Lynricsy/OneSSH/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/onessh_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/onessh_${pkgver}_linux_arm64.tar.gz")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('71487a63d3c96d2c26df2ba432e634b3fd6454cd8b3befb4563d81e8f6bf7fb7')
sha256sums_aarch64=('aa2974a3289a84d35fe41e290ea8a61d10a60146ad7cadcdee31a0b5dd79f17f')

package() {
  install -Dm755 "onessh" "${pkgdir}/usr/bin/onessh"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
