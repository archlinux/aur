# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kind2-bin
pkgver=4.0.0
pkgrel=1
pkgdesc="SMT-based model checker for Lustre programs"
arch=('x86_64' 'aarch64')
url="https://github.com/kind2-mc/kind2"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/kind2-mc/kind2/v${pkgver}/LICENSE.md")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kind2-v${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kind2-v${pkgver}-linux-arm64.tar.gz")
sha256sums=('9fca1c4a8f092dc508b04ad7b822659a7349e846a44bc12bbf8356d9a25b190f')
sha256sums_x86_64=('88a3e1dc553a466cf45406bb6e8863f66560aa46b903e546eb8297d19dc0bd59')
sha256sums_aarch64=('dc734ec60bdcd04a001aefc5908e086cdea3f722637e8035f1c7f43a741e1f10')

package() {
  install -Dm755 "kind2" "${pkgdir}/usr/bin/kind2"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
