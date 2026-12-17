# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reductstore-bin
pkgver=1.21.10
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
sha256sums_x86_64=('d8acec2f6ca21e79b0c0ea98ebd6be579487f484baf27aeeb42ba1c3dd60af49')
sha256sums_aarch64=('cde207fdb2d48f578bc0ce3ac3a769a2f8359d37eef816033e20a7058cb96e3c')

package() {
  install -Dm755 "reductstore" "${pkgdir}/usr/bin/reductstore"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
