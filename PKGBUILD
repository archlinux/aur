# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=betteralign-bin
pkgver=0.16.3
pkgrel=1
pkgdesc="Detect and fix suboptimal struct field layout in Go"
arch=('x86_64' 'aarch64')
url="https://github.com/dkorunic/betteralign"
license=('BSD-3-Clause')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/betteralign_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/betteralign_Linux_arm64.tar.gz")
sha256sums_x86_64=('ef554fdd1c760e48449dff986b61ded755520771e63b9c9adaa11b53bbea7030')
sha256sums_aarch64=('675f8b70ad9bcf9f18e02127e788e0b345682cba98609d796209c645c66188b9')

package() {
  install -Dm755 "betteralign" "${pkgdir}/usr/bin/betteralign"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
