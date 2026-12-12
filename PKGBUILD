# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rushdb-bin
pkgver=3.0.19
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
sha256sums_x86_64=('de1f5282d2a3adb16fb25e0359cdca3bf30c5154f70ae320a80abaefd245462b')
sha256sums_aarch64=('bc94f0998bdc8b684b284f3add60f03b2e8c8400cc5927716ac00dd4cb419302')

package() {
  install -Dm755 "rushdb" "${pkgdir}/usr/bin/rushdb"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
