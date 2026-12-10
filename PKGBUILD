# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=seq-db-bin
pkgver=0.84.1
pkgrel=1
pkgdesc="Scalable, high-performance log storage and query database"
arch=('x86_64' 'aarch64')
url="https://github.com/ozontech/seq-db"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/seq-db_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/seq-db_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('58d229cb884b240b8192f757c0916db77ada4e1a80a49f9d1569c5b9b3243c29')
sha256sums_aarch64=('c13aab4ff93e2094c1a693d75cc6a031a4313f2ac5a38fd13e6289497d569394')

package() {
  install -Dm755 "seq-db" "${pkgdir}/usr/bin/seq-db"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
