# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=soba-bin
pkgver=1.5.9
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
sha256sums_x86_64=('e6197d74480fbd15939f9458b6db218b345c1be446246464969d11964ea53ea1')
sha256sums_aarch64=('2b66893cf0207a01dae1726663a7a632f2069dfa1b9ca4074b8c86ebd6cc3265')

package() {
  install -Dm755 "soba" "${pkgdir}/usr/bin/soba"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
