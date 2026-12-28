# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=quickshare-bin
pkgver=0.12.4
pkgrel=1
pkgdesc="Quick and simple file sharing between devices"
arch=('x86_64' 'aarch64')
url="https://github.com/ihexxa/quickshare"
license=('LGPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ihexxa/quickshare/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/quickshare_linux_amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/quickshare_linux_arm64.zip")
sha256sums=('8e1c608ff068dae9f02ca7ed877d310f4877376f20b8458ab568152297031efc')
sha256sums_x86_64=('ffcc153570c49fc2c32e11d6542ca9b0d4b065ad2b4933dde8bb30bf27eca587')
sha256sums_aarch64=('00a982e736c12c05907b0b6331287e0be1216db8760b888833a6d586d9dfc0d2')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="dist/quickshare_linux_amd64" ;;
    aarch64) _dir="dist/quickshare_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/quickshare" "${pkgdir}/usr/bin/quickshare"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
