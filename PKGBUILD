# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=seq-db-bin
pkgver=0.84.0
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
sha256sums_x86_64=('45df55b0b9f06e1a5a941032697d528e001be0108280618bd7eb2eae803a58d7')
sha256sums_aarch64=('3acbab9e8cc1a3c56b30984abfa5821006861dd1924713698529463a0ef836ed')

package() {
  install -Dm755 "seq-db" "${pkgdir}/usr/bin/seq-db"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
