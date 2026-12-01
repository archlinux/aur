# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rotomdex-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Pokedex for the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/zdragg/rotomdex"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/rotomdex-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/rotomdex-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('0aba9f9ee1f3db8f2f12b3e643095c8bbcc2ce9500f7b6334d4e098e3e9f2504')
sha256sums_aarch64=('a1314eb197cf97189da09e111ae64519d7f6ec140c0292157844fe372a1d3894')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rotomdex-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="rotomdex-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/rotomdex" "${pkgdir}/usr/bin/rotomdex"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
