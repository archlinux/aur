# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=safe-migrate-bin
pkgver=0.17.1
pkgrel=1
pkgdesc="Check PostgreSQL migrations for operations that would take dangerous locks"
arch=('x86_64' 'aarch64')
url="https://github.com/dsecurity49/safe-migrate"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/dsecurity49/safe-migrate/v${pkgver}/LICENSE-APACHE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/safe-migrate-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/safe-migrate-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('2215644cc6cccee8d9a0723bd81cc0565aed4882b11affea51c0a9b88e255c10')
sha256sums_aarch64=('2ef2551e22239a0d89d4dd4591427fa2d2849570e42c635033198fc450d7a2dd')

package() {
  install -Dm755 "safe-migrate" "${pkgdir}/usr/bin/safe-migrate"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
