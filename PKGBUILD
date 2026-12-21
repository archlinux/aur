# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=avdslim-bin
pkgver=1.0.20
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
sha256sums_x86_64=('c4bd18f0756ade4b67f20de6181900e9e68463b4be3e4f3440f462c859cf053f')
sha256sums_aarch64=('aa01e8884c5a86756bed3756a6f487d3bf997056e2149a98d56bf36ba72cdd19')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="avdslim_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="avdslim_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/avdslim" "${pkgdir}/usr/bin/avdslim"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
