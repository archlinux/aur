# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=croft-bin
pkgver=0.2.232
pkgrel=1
pkgdesc="VS Code-style terminal UI editor"
arch=('x86_64' 'aarch64')
url="https://github.com/vitali87/croft"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/croft-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/croft-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('2ef9ad75824e2c45a72a7913499712dd6ddc7cc68be1506bec3ed0bc24906278')
sha256sums_aarch64=('1daaac2b5935fd190924871c94a637b018dc318aadc9b79571555d0c0d6b4a4a')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="croft-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="croft-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/croft" "${pkgdir}/usr/bin/croft"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
