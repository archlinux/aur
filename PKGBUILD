# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=threatcl-bin
pkgver=0.6.15
pkgrel=1
pkgdesc="Document threat models with HCL"
arch=('x86_64' 'aarch64')
url="https://github.com/threatcl/threatcl"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/threatcl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/threatcl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('f59343fa71045ad9021be2d7686506b1db5c71bbe207bf5a8856802b31c49dba')
sha256sums_aarch64=('acff809b3d97dd532574d91082c3f50fac4ed54549a4a638fcd07bd204299053')

package() {
  install -Dm755 "threatcl" "${pkgdir}/usr/bin/threatcl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
