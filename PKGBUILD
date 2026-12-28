# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=freesbc-bin
pkgver=0.10.0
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
sha256sums_x86_64=('718f68aff98dabda7dcc3ccc236d9b24396e3000b478ddfe6c902aea7171ceb4')
sha256sums_aarch64=('9a3bb8946a4ed017e85e57345dfbfd1ccb2bf13ad2ebc91c9e338a58e4ef0f28')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="freesbc_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="freesbc_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/freesbc" "${pkgdir}/usr/bin/freesbc"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
