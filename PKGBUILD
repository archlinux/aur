# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reductstore-bin
pkgver=1.21.11
pkgrel=1
pkgdesc="Time-indexed object storage for robotics and industrial IoT"
arch=('x86_64' 'aarch64')
url="https://github.com/reductstore/reductstore"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/reductstore/reductstore/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/reductstore.x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/reductstore.aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('10b795bff46fedf012a98704d94546bf172dba6c932f6c2eefda385d3ca9efc5')
sha256sums_aarch64=('19376001d6f08705bf4e9e7deaccd06666ffdace0fa1dbab24b0f015fa12bad4')

package() {
  install -Dm755 "reductstore" "${pkgdir}/usr/bin/reductstore"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
