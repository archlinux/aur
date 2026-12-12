# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=freesbc-bin
pkgver=0.9.6
pkgrel=1
pkgdesc="SIP and WebRTC edge proxy and session border controller in one binary"
arch=('x86_64' 'aarch64')
url="https://github.com/rasonyang/freesbc"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/freesbc_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/freesbc_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('4b176abb0b1dbf0ef6eef25023fdb21f12d3f56881f2de1cf4b3a7d648026e3f')
sha256sums_aarch64=('f0056a9c4f0c97ee7a003e2966423ba6fc86b6d9b17832735328526384f7009f')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="freesbc_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="freesbc_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/freesbc" "${pkgdir}/usr/bin/freesbc"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
