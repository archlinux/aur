# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lerd-bin
pkgver=2.0.2
pkgrel=1
pkgdesc="Local PHP development environment"
arch=('x86_64' 'aarch64')
url="https://github.com/lerd-env/lerd"
license=('MIT')
depends=('glib2' 'glibc' 'gtk3' 'libayatana-appindicator')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/lerd_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/lerd_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('a5289da04420e9cc74b34f7fc83949e8bb057eddc2916ff64e38e42af470955d')
sha256sums_aarch64=('7c8210fc6e5f819d790ef8632750bd5b01345eed05f103a3bbed0c8e32d08825')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="." ;;
    aarch64) _dir="." ;;
  esac
  install -Dm755 "${_dir}/lerd" "${pkgdir}/usr/bin/lerd"
  install -Dm755 "${_dir}/lerd-tray" "${pkgdir}/usr/bin/lerd-tray"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
