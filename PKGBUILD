# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rushdb-bin
pkgver=3.0.18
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
sha256sums_x86_64=('9a696c7948e1e652013576b532729c2e3368f97f529261598d0af670dceac303')
sha256sums_aarch64=('9f6ab18d6e1f907364e59b79d4328c2ce919be2af86f9df5841d55866bf335e7')

package() {
  install -Dm755 "rushdb" "${pkgdir}/usr/bin/rushdb"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
