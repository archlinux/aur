# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cadmpeg-bin
pkgver=0.7.2
pkgrel=1
pkgdesc="Convert between CAD formats"
arch=('x86_64' 'aarch64')
url="https://github.com/cadmpeg/cadmpeg"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/cadmpeg-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/cadmpeg-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('508aaa1c25a73c3c9675d768571bb6f5a2a8b1abbf466b68ad44df1888affeb4')
sha256sums_aarch64=('eba8bb7a8d4c5e1271253fe1761784adc55bd3b41b991ba2cfbe6df308cfab12')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="cadmpeg-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="cadmpeg-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/cadmpeg" "${pkgdir}/usr/bin/cadmpeg"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-docs" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
