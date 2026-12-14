# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=go-mtree-bin
pkgver=0.8.0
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
sha256sums_x86_64=('732bf66000c075e2ed3d2b75c6c12ecb2dcf3c6664f14f132b7cb88f360b4757')
sha256sums_aarch64=('e5395fe6ba5d0dc2808673c1fba2de46345cc698281768f8e0023614567d431f')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/gomtree"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
