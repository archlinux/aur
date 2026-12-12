# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=frps-onekey-bin
pkgver=0.72.1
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
sha256sums_x86_64=('2cd1ea94ad059d457d52a74a5346fa7807ed196187405e834f5547df20ee4394')
sha256sums_aarch64=('3e871c34999cc25a20078fe3ccd3e58c6bdd339abe7a07320c5431cb08f0ce2d')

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
