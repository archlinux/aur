# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=xn-ptts-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="Phonon text-to-speech inference using xn"
arch=('x86_64' 'aarch64')
url="https://github.com/gradium-ai/xn-ptts"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ptts-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ptts-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('71bde07804987b3a2fb55eac0228c5c16658e275e43b8d7d258a139d8c8078b1')
sha256sums_aarch64=('77fc12f1fcd45afd4ebc73bc2b7e314d66b1df961bd09313c24681bfd9861081')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="ptts-${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="ptts-${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/ptts" "${pkgdir}/usr/bin/ptts"
  install -Dm644 "${_dir}/LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
