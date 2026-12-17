# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rushdb-bin
pkgver=3.0.20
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
sha256sums_x86_64=('8dd9b8625578b031fa332be28bbed90ae31da7197a7909c733ee788100d7d4c3')
sha256sums_aarch64=('ede30cf28f7895f9862724773ad383dbcecbf6efae4894d3575480f77b19fe11')

package() {
  install -Dm755 "rushdb" "${pkgdir}/usr/bin/rushdb"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
