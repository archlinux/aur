# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zakura-bin
pkgver=1.11.1
pkgrel=1
pkgdesc="Zcash full node"
arch=('x86_64' 'aarch64')
url="https://github.com/zakura-core/zakura"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/zakura-core/zakura/v${pkgver}/LICENSE-APACHE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zakurad-v${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zakurad-v${pkgver}-linux-aarch64.tar.gz")
sha256sums=('f8f096ab5ee815515b5db3c5764754cb2efa38f19e9d93dfe509c09850b2ecc2')
sha256sums_x86_64=('53198c197536e2a8d208701670b00819d8353e92fc4738c533a36ce65820bf3f')
sha256sums_aarch64=('8b78b14493a97607217906acb85c08badb553962903e448c2e79b335de47224e')

package() {
  install -Dm755 "./bin/zakurad" "${pkgdir}/usr/bin/zakurad"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
