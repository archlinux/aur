# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=quinjet-bin
pkgver=0.0.96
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
sha256sums_x86_64=('5d5b348ba00f045d6369ffec87c8190be7e6b8cc96f5b1b9a840d1b65030cb06')
sha256sums_aarch64=('8d15cf8aabd07133281ce2f23ac163eac1556ece44e3a062f8e3992be67d0e1e')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/quinjet"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
