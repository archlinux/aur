# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=celer-bin
pkgver=0.6.3
pkgrel=1
pkgdesc="Lightweight C/C++ package manager driven by TOML"
arch=('x86_64')
url="https://github.com/celer-pkg/celer"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/celer-pkg/celer/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/celer-amd64-linux.tar.gz")
sha256sums=('6747fad57bddc611e5e281021bc547a6bdd53872491da12691793eab83fe3076')
sha256sums_x86_64=('a9fcfb9f20d8a33b76f6883f96c036f389ccc69d3dc5bdb3308272cf600dc462')

package() {
  install -Dm755 "celer" "${pkgdir}/usr/bin/celer"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
