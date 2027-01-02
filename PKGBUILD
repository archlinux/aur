# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=onessh-bin
pkgver=0.2.3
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
sha256sums_x86_64=('0f8ddd7178be1039ca98fc11c522409c47e93361f1a30e296e78643c968f14ec')
sha256sums_aarch64=('a36dbf07f45280a910113facf9d405017de73d09b83c8429bb64e47239746922')

package() {
  install -Dm755 "onessh" "${pkgdir}/usr/bin/onessh"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
