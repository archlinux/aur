# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cyberapi-bin
pkgver=0.8.0
pkgrel=1
pkgdesc="Small, fast API client built on GPUI"
arch=('x86_64' 'aarch64')
url="https://github.com/vicanso/cyberapi"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cyberapi-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cyberapi-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('4147eaff80f905c8acf011dc000bcbe53dd1bdd0eabda19431fd01b23cba5c11')
sha256sums_aarch64=('6b0f304d3f1b1cf5f04356ca4db46f17f5b87dda0d7a054be03c5b0de7dd656d')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="cyberapi-${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="cyberapi-${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/cyberapi" "${pkgdir}/usr/bin/cyberapi"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
