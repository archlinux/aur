# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=betteralign-bin
pkgver=0.16.2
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
sha256sums_x86_64=('7381cb0227acffc5b388a9d0a122f83dbd1645e28b95d517a5148b170c5177ab')
sha256sums_aarch64=('6d61475e67f6a4c51753e7febf42f900c90f67aab6349b40939424e7a8068266')

package() {
  install -Dm755 "betteralign" "${pkgdir}/usr/bin/betteralign"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
