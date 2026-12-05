# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=calepin-bin
pkgver=0.0.65
pkgrel=1
pkgdesc="Computational notebooks in Typst"
arch=('x86_64' 'aarch64')
url="https://github.com/vincentarelbundock/calepin"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/calepin-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/calepin-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('73cbbe8f3e81fd762e82599c1c8ec519c8260abe4fb08d181b44f70875e528dd')
sha256sums_aarch64=('d5682bfb93d5e0023550a5c98bf0ae66ec78c6a1da3dd03c08864fad95aa11b9')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="calepin-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="calepin-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/calepin" "${pkgdir}/usr/bin/calepin"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
