# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=clawhip-bin
pkgver=0.6.21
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
sha256sums_x86_64=('f3dcb97937a22c6b22c5c85f77d44c1a28edac232c54ce063ca44c214c3e783b')
sha256sums_aarch64=('d5560cefc05f74b8fd797482bb8cead5bea64dd6b7724938b85b81fb3a5437ae')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="clawhip-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="clawhip-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/clawhip" "${pkgdir}/usr/bin/clawhip"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
