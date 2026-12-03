# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=calepin-bin
pkgver=0.0.64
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
sha256sums_x86_64=('251aa5c18487f160fdb5a2059255f5f307704d88dfad531e0f96178ebe8f8aa4')
sha256sums_aarch64=('d2b62ca9024198e0b774846f30333ddc089fec5c60039f42544093318cf194d7')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="calepin-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="calepin-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/calepin" "${pkgdir}/usr/bin/calepin"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
