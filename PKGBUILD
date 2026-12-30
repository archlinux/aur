# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=adrs-bin
pkgver=0.15.1
pkgrel=1
pkgdesc="Architectural Decision Record tool"
arch=('x86_64' 'aarch64')
url="https://github.com/joshrotenberg/adrs"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/adrs-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/adrs-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('f5c474c95ba67af5ff232b69fb3671e3fecdf956f45112b0cb1aef1aae33fb4f')
sha256sums_aarch64=('3be05efb5208440b62a8d7985c8c345681dd4c76ad1217254ca99e85bd78edd3')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="adrs-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="adrs-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/adrs" "${pkgdir}/usr/bin/adrs"
  install -Dm644 "${_dir}/LICENSE-APACHE-2.0" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
