# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=celer-bin
pkgver=0.6.6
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
sha256sums_x86_64=('9681eb8391c03ef716180e99f00dd31685bdb456ce8945a04a32cacebd1f1636')

package() {
  install -Dm755 "celer" "${pkgdir}/usr/bin/celer"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
