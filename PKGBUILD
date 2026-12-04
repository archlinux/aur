# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=go-mtree-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="File systems verification utility and library, in likeness of mtree(8)"
arch=('x86_64' 'aarch64')
url="https://github.com/vbatts/go-mtree"
license=('BSD-3-Clause')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/vbatts/go-mtree/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/gomtree.linux.amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/gomtree.linux.arm64")
sha256sums=('ef4e53d83096be56dc38dbf9bc8ba9e3068bec1ec37c179033d1e8f99a1c2a95')
sha256sums_x86_64=('c7a9d68d52ec9bfc7d0ad0695daaed1a36a6fa5ab91aeccca3c32227782165d2')
sha256sums_aarch64=('30521b2b114b4924bd75ff87ff359fc23d2bd1b132be66d7cc79344d7cb4eca9')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/gomtree"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
