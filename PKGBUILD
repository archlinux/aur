# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=foremerge-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="Catch intent conflicts between branches before code conflicts"
arch=('x86_64' 'aarch64')
url="https://github.com/naw103/foremerge"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/naw103/foremerge/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/foremerge-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/foremerge-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('ed1cd2a51b6f5bf16fde32ef588f51928e39d7e50d1a3e0cae5e1621a9cf4fa9')
sha256sums_aarch64=('442ad00aeccc136313ebef66b932bd17aaeb5af20347a7fd502a8dbeda32c473')

package() {
  install -Dm755 "foremerge" "${pkgdir}/usr/bin/foremerge"
  install -Dm755 "fmg" "${pkgdir}/usr/bin/fmg"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
