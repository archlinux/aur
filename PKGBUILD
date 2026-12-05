# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=stdrename-bin
_pkgname=stdrename
pkgver=1.3.0
pkgrel=1
pkgdesc="Rename all files in a folder to one naming convention such as snake_case or camelCase"
arch=('x86_64')
url="https://github.com/gadiguibou/stdrename"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/gadiguibou/stdrename/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/stdrename-x86_64-unknown-linux-gnu")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('e9430f14d71200410b39333f4b0d0623ef57f9e1ae041f615b71080f83da597d')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/stdrename"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
