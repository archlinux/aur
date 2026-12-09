# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bit-tui-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="Logo designer for the terminal with ANSI fonts, gradients, shadows and multi-format export"
arch=('x86_64' 'aarch64')
url="https://github.com/paulilaaso/bit"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'bit')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/bit_${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/bit_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('d7928dd1df063c1bb2fb3fa11045cac6f9e26c361f7edd374b3ebb764feb110e')
sha256sums_aarch64=('077bab901981cdfaa59c7640542a9e01f919ef39ad074cefc4f9c81bde9913cc')

package() {
  install -Dm755 "bit" "${pkgdir}/usr/bin/bit"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
