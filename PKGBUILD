# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reductstore-bin
pkgver=1.21.9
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
sha256sums_x86_64=('847f6dd87be4a0ca37477154775e69e5327cd12e3a7903ba9c175e62bacbefe5')
sha256sums_aarch64=('fa17f74e5a028fe3bb105b9d06034e2cb42a7585396323365f3bc8d757083a26')

package() {
  install -Dm755 "reductstore" "${pkgdir}/usr/bin/reductstore"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
