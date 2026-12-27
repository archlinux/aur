# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dgxtop-bin
pkgver=3.2.0
pkgrel=1
pkgdesc="Terminal monitor for NVIDIA GPUs and DGX Spark systems"
arch=('x86_64' 'aarch64')
url="https://github.com/DennySORA/dgxtop"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/DennySORA/dgxtop/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dgxtop-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dgxtop-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('57a4eb4c8c16113c99de7b7b640c0e7884efb515ce6ba1da41506ea02d28976b')
sha256sums_aarch64=('aa107a392506f6be8e5154e221933ac4260623404288531984a8a5743ea831a3')

package() {
  install -Dm755 "dgxtop" "${pkgdir}/usr/bin/dgxtop"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
