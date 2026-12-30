# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=soba-bin
pkgver=1.5.10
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
sha256sums_x86_64=('21e5d5e03ba3e0bad24f5ed284ff84aee973af24c1750282cdcb8cfc28ce3a6a')
sha256sums_aarch64=('a51387b1c5538cdb0916e348a40325b575fe9aef30d0211e088a7dbe8cf4d672')

package() {
  install -Dm755 "soba" "${pkgdir}/usr/bin/soba"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
