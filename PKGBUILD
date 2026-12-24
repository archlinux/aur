# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rushdb-bin
pkgver=3.0.23
pkgrel=1
pkgdesc="Graph, vector and analytics database for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/rush-db/rushdb"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rushdb-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rushdb-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('3889bd25ac676ab651a1af1351821b9f1565e5935f3d7c690906e22aa06e3026')
sha256sums_aarch64=('6a43e9318628d663bff4d2a4901627ed8a85caf36cd1df746e23ba3eca4e5845')

package() {
  install -Dm755 "rushdb" "${pkgdir}/usr/bin/rushdb"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
