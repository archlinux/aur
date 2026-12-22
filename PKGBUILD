# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cyberapi-bin
pkgver=0.9.1
pkgrel=1
pkgdesc="Small, fast API client built on GPUI"
arch=('x86_64' 'aarch64')
url="https://github.com/vicanso/cyberapi"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cyberapi-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cyberapi-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('37f4c71092ac9534457a16c11e85127d39b223d102c9a2b59dd0ab0b80c63f45')
sha256sums_aarch64=('a8423e8c3b6e5a1a587eb5957d3b819d4bfaef5ac3a0611ca65f48ff952312ad')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="cyberapi-${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="cyberapi-${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/cyberapi" "${pkgdir}/usr/bin/cyberapi"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
