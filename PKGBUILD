# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=frps-onekey-bin
pkgver=0.73.0
pkgrel=1
pkgdesc="Frp server one-click configuration script"
arch=('x86_64' 'aarch64')
url="https://github.com/mvscode/frps-onekey"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/frp_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/frp_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('9fdf16309634dcee8ef9158de71384a923b7d0ddaa9a20bce86bcbab4d79a32e')
sha256sums_aarch64=('c90ec4f6d315ec016f238b30057bf1040346b3d6105ac1e09e4ac350a9cd2efa')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="frp_${pkgver}_linux_amd64" ;;
    aarch64) _dir="frp_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/frpc" "${pkgdir}/usr/bin/frpc"
  install -Dm755 "${_dir}/frps" "${pkgdir}/usr/bin/frps"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
