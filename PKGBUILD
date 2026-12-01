# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cuqueclicker-bin
pkgver=1.2.1
pkgrel=1
pkgdesc="Idle-clicker game for the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/flipbit03/cuqueclicker"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/flipbit03/cuqueclicker/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/cuqueclicker_linux_x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/cuqueclicker_linux_aarch64")
sha256sums=('8d59575047263f1b72f8758b5613ee0df8ab8388ec0ec18fa9e2eceb87075d9d')
sha256sums_x86_64=('ca6e8753c3a425d0259e52282dc0d8de5f1bf077847987f54c9738994380c238')
sha256sums_aarch64=('0af0be7c00cdf25080e6d63df56c155d5aa526ddea800d9d11cbf490309a37a8')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/cuqueclicker"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
