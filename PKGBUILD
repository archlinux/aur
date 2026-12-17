# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=onessh-bin
pkgver=0.2.2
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
sha256sums_x86_64=('e724b06bd4c143019adca266952caff954917e2ec7ef4bd4c3284b18e62d95dc')
sha256sums_aarch64=('30bf293b52b4e1959ca0135390f13c8a362eaff14ee5c29e14ec4f2e1eb9652c')

package() {
  install -Dm755 "onessh" "${pkgdir}/usr/bin/onessh"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
