# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=safe-migrate-bin
pkgver=0.16.0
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
sha256sums_x86_64=('ed9342059a8eb32fc5c7f6da8b0eab7c62de366d11636c3f7bec56b7ab329b18')
sha256sums_aarch64=('00f2fb7e41e3f3b587c59703dc4840bf295a30ad74af6b8705aa8c6acfde147e')

package() {
  install -Dm755 "safe-migrate" "${pkgdir}/usr/bin/safe-migrate"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
