# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=g1c-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Terminal UI for managing Google Cloud instances, in the style of k9s"
arch=('x86_64' 'aarch64')
url="https://github.com/nlamirault/g1c"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/nlamirault/g1c/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/g1c_linux_amd64_v${pkgver}")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/g1c_linux_arm64_v${pkgver}")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('c858ece948b7abbf7b200e66343fe09dbf1771893503e7f8077f581de1f689eb')
sha256sums_aarch64=('4dc80d9f35e1bb57147d908eb0b5210115f8ff06d89e2d155de6e22fd28e91e6')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/g1c"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
