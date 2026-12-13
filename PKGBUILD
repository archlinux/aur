# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wado-bin
pkgver=0.0.52
pkgrel=1
pkgdesc="Wado programming language"
arch=('x86_64' 'aarch64')
url="https://github.com/wado-lang/wado"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/wado-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/wado-linux-aarch64.tar.gz")
sha256sums_x86_64=('d672238592f176419dbd1e87235ee1476c4671fbf9a268f6434ff22c946f743b')
sha256sums_aarch64=('ce5cffee9e98565e4d98f04c28a184cd6bee879c89572ed4e5a645910d5da081')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="wado-linux-x86_64" ;;
    aarch64) _dir="wado-linux-aarch64" ;;
  esac
  install -Dm755 "${_dir}/wado" "${pkgdir}/usr/bin/wado"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
