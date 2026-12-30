# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=calabi-bin
pkgver=2.16.0
pkgrel=1
pkgdesc="Self-hosted HTTPS tunnels and private end-to-end encrypted mesh"
arch=('x86_64' 'aarch64')
url="https://github.com/calabinet/calabi"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/calabinet/calabi/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/calabi-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/calabi-linux-arm64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('430d49d8003ff9e94bdf6bb1b498752f5df909f3a23f5b489615d7062d5f3535')
sha256sums_aarch64=('b89dfbef6b6cf95030381435a73adb2d85492c9d02fa94958b70778085e4c587')

package() {
  install -Dm755 "calabi" "${pkgdir}/usr/bin/calabi"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
