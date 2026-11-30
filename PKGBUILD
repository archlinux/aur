# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=monbooru-bin
pkgver=1.25.0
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
sha256sums_x86_64=('009f8cb0a8296bf7dd3e033b5b354a954bf4aa2fb1f60f01d9f0ac7e266bc4bf')
sha256sums_aarch64=('d965507b4fe63e6dcc977da305c0af5800cce19f969984d1a07bb336c08c9787')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="monbooru_${pkgver}_portable_lite_linux_amd64" ;;
    aarch64) _dir="monbooru_${pkgver}_portable_lite_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/monbooru" "${pkgdir}/usr/bin/monbooru"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
