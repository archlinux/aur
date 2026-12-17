# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=xn-ptts-bin
pkgver=0.9.0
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
sha256sums_x86_64=('29ef8439d772bc67420f51279647fa6491bab4abac8c1e68de61a09b498bfdec')
sha256sums_aarch64=('b463a12780c40ca01636352bf76caa5dd9fb0e461a3d048ff3e5451ee4c1cd39')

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
