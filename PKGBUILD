# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=indexer-bin
pkgver=3.12.0
pkgrel=1
pkgdesc="Algorand blockchain indexer"
arch=('x86_64')
url="https://github.com/algorand/indexer"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/indexer_Linux_x86_64_${pkgver}.tar.gz")
sha256sums_x86_64=('24ad54c04a5a122916fe14631629e5712384301ea6386e65a82af328e3b4b8bd')

package() {
  install -Dm755 "algorand-indexer" "${pkgdir}/usr/bin/algorand-indexer"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
