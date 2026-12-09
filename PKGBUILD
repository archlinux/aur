# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mindfs-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Access your personal AI agents and workstation data anywhere, anytime through MindFS"
arch=('x86_64' 'aarch64')
url="https://github.com/a9gent/mindfs"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/a9gent/mindfs/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mindfs_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mindfs_v${pkgver}_linux_arm64.tar.gz")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('8badc937e45195cc7dbf1d2104c1743286a6b60d204fd9d31ac905408e1684e7')
sha256sums_aarch64=('512c32e4b47e5d65bc82733b0e83e4ab33001875699bd6298fac474fd14332c0')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="mindfs_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="mindfs_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/mindfs" "${pkgdir}/usr/bin/mindfs"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
