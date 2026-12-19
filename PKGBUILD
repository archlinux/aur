# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=adrs-bin
pkgver=0.14.1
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
sha256sums_x86_64=('dd67e0cfc31597cf3d98ab70ca7ff647df67ea52780a061cd51525d59b2c3730')
sha256sums_aarch64=('32208665a1c1453d9e21add6046ce1d060c2ea5e7ffb1a4a64c9768369bdcb12')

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
