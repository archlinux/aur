# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cyberapi-bin
pkgver=0.11.0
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
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cyberapi-${pkgver}-aarch64-unknown-linux-gnu-fast.tar.gz")
sha256sums_x86_64=('97bbc4b299f72d8c90fabcec4b74816e9beaa00f7af45a73c46682ec1c1f605d')
sha256sums_aarch64=('ceec30694125ddd01babf8f6e9e2d278bd40762d2987e134a13ae57545b1493d')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="cyberapi-${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="cyberapi-${pkgver}-aarch64-unknown-linux-gnu-fast" ;;
  esac
  install -Dm755 "${_dir}/cyberapi" "${pkgdir}/usr/bin/cyberapi"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
