# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=akca-bin
pkgver=0.3.3
pkgrel=1
pkgdesc="Web security scanner"
arch=('x86_64' 'aarch64')
url="https://github.com/akha-security/akca"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/akha-security/akca/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/akca-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/akca-linux-arm64")
sha256sums=('f4d9b0aad8ff9e650f5890fa3eeb7c1311479cab901f8a9b416a2d9acaf54266')
sha256sums_x86_64=('4962e78d4cea08c3a9ee069813f6b5d9b7f046acc97bb6ce34c593f684ba0b8a')
sha256sums_aarch64=('d52e711b28ea6e24cf0ae6e10ff14c1ad18c6a8c35cfd8a68f23a85118eae326')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/akca"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
