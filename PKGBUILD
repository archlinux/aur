# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=quinjet-bin
pkgver=0.0.97
pkgrel=1
pkgdesc="Keyboard-first Git client for the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/pulkitxm/quinjet"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/pulkitxm/quinjet/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/quinjet-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/quinjet-linux-aarch64")
sha256sums=('edf3ac0c3211270c081f24a27b3569fcd8ff4002ba2a90bb9da8128ae84ca47d')
sha256sums_x86_64=('0a63534c81a87dcbbe70878fab04112e30fd47ca6dbe24a029d1d78091a7a252')
sha256sums_aarch64=('8672540c13148a7bf0dc6906df60a31b388e9eb80a3b94a755b4985189506d67')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/quinjet"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
