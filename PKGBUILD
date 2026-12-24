# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=akca-bin
pkgver=0.3.7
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
sha256sums_x86_64=('6c4c721d4166079a203541e4cf77e3e07806636c0402bcdea808289eef3ee8ab')
sha256sums_aarch64=('fb0e459cbc4bfd22917d77fadb0dc0ceefd16a7c0849e94de87e34cfac9f3848')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/akca"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
