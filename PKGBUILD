# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openrun-bin
pkgver=1.2612.31
pkgrel=1
pkgdesc="Deployment platform for internal tools"
arch=('x86_64' 'aarch64')
url="https://github.com/openrundev/openrun"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/openrun-v${pkgver}-linux-amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/openrun-v${pkgver}-linux-arm64.zip")
sha256sums_x86_64=('8a99931fc9c538987c8a267cc4482264e552d10ad724240ce927d6c0c7768a82')
sha256sums_aarch64=('ba903e96749a4d6801ca346a54e1a5d0c62a8128a6ba6f0618db82d10fc2bf05')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="openrun-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="openrun-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/openrun" "${pkgdir}/usr/bin/openrun"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
