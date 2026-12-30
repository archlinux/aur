# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=clawhip-bin
pkgver=0.6.20
pkgrel=1
pkgdesc="Event-to-channel notification router for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/Yeachan-Heo/clawhip"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/clawhip-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/clawhip-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('b6fb7c9c79475bbf0b08a6b6c0eeb248d3eb00c05119546d4eea3e535cb79130')
sha256sums_aarch64=('f919f5b8793046e764916875809654e66f887a6debb33d35d245f9ab134d2ccc')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="clawhip-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="clawhip-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/clawhip" "${pkgdir}/usr/bin/clawhip"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
