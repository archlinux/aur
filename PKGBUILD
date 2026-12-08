# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sqz-bin
pkgver=2.2.0
pkgrel=1
pkgdesc="Context compression for AI coding agents that shrinks tool output before it reaches the model"
arch=('x86_64' 'aarch64')
url="https://github.com/ojuschugh1/sqz"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ojuschugh1/sqz/v${pkgver}/LICENSE-APACHE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/sqz-v${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/sqz-v${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('2b05ca3027f42312bc8f2addd9cc99468512a3a9c229e885e13e362c3546a7fe')
sha256sums_aarch64=('5abdb8d2e01a99708b2e727a096dfda91fbd2022ec4301b66f46b829e973c443')

package() {
  install -Dm755 "sqz" "${pkgdir}/usr/bin/sqz"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
