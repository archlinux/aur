# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=croft-bin
pkgver=0.2.314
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
sha256sums_x86_64=('fba38729acbec72d73f4d4f81296c3c6334caddd6a0d2af72936ff2c11e5add3')
sha256sums_aarch64=('0bff13a9d5f2acc4ea1269739589dd73be1eca0ed9a3d42be1df692ba7822418')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="croft-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="croft-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/croft" "${pkgdir}/usr/bin/croft"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
