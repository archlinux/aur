# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=go-replace-bin
pkgver=27.9.0
pkgrel=1
pkgdesc="Search and replace text in files, with line and template modes"
arch=('x86_64' 'aarch64')
url="https://github.com/webdevops/go-replace"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/webdevops/go-replace/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/go-replace.linux.amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/go-replace.linux.arm64")
sha256sums=('894c57e850410d1cc351cc66d57d2b1249d1adec27c7925f00b7b668785d5801')
sha256sums_x86_64=('9f5624db066b1307e2443614f1945514786a5163bf015cea330697c35a1674ff')
sha256sums_aarch64=('c9768209d922cb2c1c0d849ce396d50f923869d20e17177ca5d98f557f1cf6e2')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/go-replace"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
