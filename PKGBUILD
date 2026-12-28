# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=jscpd-bin
pkgver=5.5.0
pkgrel=1
pkgdesc="Copy/paste detector for source code"
arch=('x86_64' 'aarch64')
url="https://github.com/kucherenko/jscpd"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/jscpd-linux-x64-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/jscpd-linux-arm64-gnu.tar.gz")
sha256sums_x86_64=('3ba60fd25d4aef361fbce189d57f1f08cf072ea99e4643fb4e53f06c3f01e28a')
sha256sums_aarch64=('1cf258d02a9a15f8602af087fe1ec8a5ae5cd1bd76f60ef7c1c48b4325369bfc')

package() {
  install -Dm755 "jscpd" "${pkgdir}/usr/bin/jscpd"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
