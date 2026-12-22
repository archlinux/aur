# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openrun-bin
pkgver=1.2612.210
pkgrel=1
pkgdesc="Deployment platform for internal tools"
arch=('x86_64' 'aarch64')
url="https://github.com/openrundev/openrun"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/openrun-v${pkgver}-linux-amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/openrun-v${pkgver}-linux-arm64.zip")
sha256sums_x86_64=('2f00ac7e12f651dbad0f40c6587f2ba9910d569bb2082a289fdff40ce01de601')
sha256sums_aarch64=('653f8021430a2a20007e5186a4fbf62ff32bbbd1b451b3e68e0d32d4060fc3c4')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="openrun-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="openrun-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/openrun" "${pkgdir}/usr/bin/openrun"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
