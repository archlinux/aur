# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=seq-db-bin
pkgver=0.85.0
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
sha256sums_x86_64=('a5eee3dc77eb2c108e8fc847f57f6569bf9ee1914e517c969438571f7fbf475d')
sha256sums_aarch64=('5566388861f432b2b69f5fbdc3c3a35f923d9cee6efb598ac04e64c144a267f4')

package() {
  install -Dm755 "seq-db" "${pkgdir}/usr/bin/seq-db"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
