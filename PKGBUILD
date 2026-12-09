# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=monbooru-bin
pkgver=1.25.1
pkgrel=1
pkgdesc="Self-hosted booru-style gallery for personal image collections"
arch=('x86_64' 'aarch64')
url="https://github.com/monbooru/monbooru"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/monbooru_${pkgver}_portable_lite_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/monbooru_${pkgver}_portable_lite_linux_arm64.tar.gz")
sha256sums_x86_64=('f11c62ddd64847a0fc35e3a8c73b6029648319f993414a8321d14ac864858d22')
sha256sums_aarch64=('8e867ae26c485724cee6558a09196422939e13d5b543b05fe6141e69a7332fc5')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="monbooru_${pkgver}_portable_lite_linux_amd64" ;;
    aarch64) _dir="monbooru_${pkgver}_portable_lite_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/monbooru" "${pkgdir}/usr/bin/monbooru"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
