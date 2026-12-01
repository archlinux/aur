# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openrun-bin
pkgver=1.2611.300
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
sha256sums_x86_64=('3e51cf3810242c80b14081a665607881cd1c76b89681657fb2d537d9a35ccc3e')
sha256sums_aarch64=('3e42380f7bfc1e8cc6cb5da1033b9e5f1f9c0daf9652fcc82ab081f90f5b15c6')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="openrun-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="openrun-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/openrun" "${pkgdir}/usr/bin/openrun"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
