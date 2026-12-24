# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openrun-bin
pkgver=1.2612.230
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
sha256sums_x86_64=('5b1035de45d0c83b18cb56335af74db78f17c16d085dca56a0a5ba1afd70815f')
sha256sums_aarch64=('41a3297fbbe85eb3aaa279a6a68fcd2fdec7a05d2b7c6a8d1765ac935f505d36')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="openrun-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="openrun-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/openrun" "${pkgdir}/usr/bin/openrun"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
