# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=the0-bin
pkgver=1.26.2
pkgrel=1
pkgdesc="Open-source algorithmic trading engine"
arch=('x86_64' 'aarch64')
url="https://github.com/alexanderwanyoike/the0"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/alexanderwanyoike/the0/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/the0-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/the0-linux-arm64")
sha256sums=('1c098e124c5d0368cbaaaac3038d90ab834881b8dec8ee04b4ad39a3035c4792')
sha256sums_x86_64=('afeb5782ee24d77a059eb8e275d3af4eca724ca440554a7f14c52d805b89708c')
sha256sums_aarch64=('cbfd94d6826a3dea6e6a4ed628dfd7d1c75e04e4b99729638a7f3c088a6f06b7')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/the0"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
