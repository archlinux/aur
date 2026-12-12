# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ayaflow-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="eBPF-based network traffic analyzer"
arch=('x86_64' 'aarch64')
url="https://github.com/DavidHavoc/ayaFlow"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/DavidHavoc/ayaFlow/v${pkgver}/LICENSE-APACHE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/ayaflow-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/ayaflow-linux-arm64")
sha256sums=('ca6ca28f9d66737005a1bc0b1b830dc791bece3903b34fd8a4914c8aed3e72eb')
sha256sums_x86_64=('4be82d5decd1ba0a545726d40dd1a2a8f0a3a472d4d9500d2e3cfff9f1a66591')
sha256sums_aarch64=('f2baa38a896df3e54904fb057ffee7047d8097fa3a2c7ba0a1fd02fe10b9b55c')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ayaflow"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
