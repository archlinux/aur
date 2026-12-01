# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=helix-trainer-bin
pkgver=0.6.2
pkgrel=1
pkgdesc="Master Helix editor keybindings through interactive practice"
arch=('x86_64' 'aarch64')
url="https://github.com/bug-ops/helix-trainer"
license=('MIT')
depends=('alsa-lib' 'glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/helix-trainer-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/helix-trainer-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('58b6503c7331fdc4c2c198858463733682a0cf39afba559485c123a898f375b5')
sha256sums_aarch64=('95d5c72e68e95665a06a20388a88de57c9825eb80d586caf5775926369b61262')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="helix-trainer-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="helix-trainer-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/helix-trainer" "${pkgdir}/usr/bin/helix-trainer"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
