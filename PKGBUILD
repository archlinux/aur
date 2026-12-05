# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lan-orangutan-bin
_pkgname=lan-orangutan
pkgver=4.0.0
pkgrel=1
pkgdesc="Self-hosted LAN device discovery tool with a web dashboard"
arch=('x86_64' 'aarch64')
url="https://github.com/291-group/lan-orangutan"
license=('MIT')
depends=('glibc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/291-group/lan-orangutan/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/orangutan-linux-amd64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/orangutan-linux-arm64.tar.gz")
sha256sums=('4ad1f3d8656e8cf8c4c708f1777a8266abc33933e44ad734f3f8ffbeac2749bd')
sha256sums_x86_64=('7e727d223b3e9cb253d488999c064905f7c1cc2fbd3142bbd48aefc8bce533bf')
sha256sums_aarch64=('3d3e3b0e7039c9863f68ff65d858b730d80eccf5aaa092a79cc9aed49d5642fe')

package() {
  local _arch
  case "${CARCH}" in
    x86_64) _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
  esac
  install -Dm755 "orangutan-linux-${_arch}" "${pkgdir}/usr/bin/orangutan"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
