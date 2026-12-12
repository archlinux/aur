# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=codeaf-bin
_pkgname=codeaf
pkgver=0.9.0
pkgrel=1
pkgdesc="Open-source software factory for open models"
arch=('x86_64' 'aarch64')
url="https://github.com/agent-field/codeaf"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/agent-field/codeaf/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/codeaf-linux-amd64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/codeaf-linux-arm64")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('33c288fd2b2c97415b36cd2a0403ee3f84c449465374d95953f70e99a2f3fe6e')
sha256sums_aarch64=('fbb6b56111c297d3fea74e8efa9efbefd3b417b2dd354be9e5857ee3859220f8')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/codeaf"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
