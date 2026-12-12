# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=avdslim-bin
pkgver=1.0.18
pkgrel=1
pkgdesc="Reduce Android Virtual Device emulator RAM usage"
arch=('x86_64' 'aarch64')
url="https://github.com/kdbhalala/avdslim"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/avdslim_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/avdslim_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('662e6ccf9917ae5828d35973d42cb9b2d9b8a1117a60715d07ce562a2a35a634')
sha256sums_aarch64=('d1532ed44ecf362678869c39d25f62ab4ba00f600e2d03a3e3d3e57b333385bf')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="avdslim_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="avdslim_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/avdslim" "${pkgdir}/usr/bin/avdslim"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
