# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=soba-bin
pkgver=1.5.11
pkgrel=1
pkgdesc="Automated, encrypted backups of Git repositories from many hosting services"
arch=('x86_64' 'aarch64')
url="https://github.com/jonhadfield/soba"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/jonhadfield/soba/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/soba_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/soba_linux_arm64.tar.gz")
sha256sums=('159e63eece009f4c313d97d76813cb9eb0f33fb04002e5612f4e7ac1a3c43dc6')
sha256sums_x86_64=('fc808dd11d2c3273aa870c12ae272c0485c476a0101b9f4f20d702633bc0c826')
sha256sums_aarch64=('0a6eddd89d0c00965ace0f3155549e79524266401d98af701482c8b97285cdc7')

package() {
  install -Dm755 "soba" "${pkgdir}/usr/bin/soba"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
