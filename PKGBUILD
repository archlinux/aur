# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=safe-migrate-bin
pkgver=0.17.0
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
sha256sums_x86_64=('da050a7e366fd39332a2b79c7c4d4b177ee275b4fc776d984d705f04eb0900ab')
sha256sums_aarch64=('5fb829986f4487a774060f57212d61c7bda35ee626b5a6f6bb47c78fe7128d8c')

package() {
  install -Dm755 "safe-migrate" "${pkgdir}/usr/bin/safe-migrate"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
