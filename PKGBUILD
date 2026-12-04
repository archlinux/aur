# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rsrc-bin
pkgver=0.10.2
pkgrel=1
pkgdesc="Tool for embedding .ico & manifest resources in Go programs for Windows"
arch=('x86_64')
url="https://github.com/akavel/rsrc"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/akavel/rsrc/v${pkgver}/LICENSE.txt")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/rsrc_linux_amd64")
sha256sums=('0c2f900f9fed482de306f8e66fc2f2d1cf52e0e49218237bdcde6f68fad228e6')
sha256sums_x86_64=('ea59e9354a8e2adabebb3a46389324df63f48fc3a575e4cfdc7cee753e8cdd28')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/rsrc"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
