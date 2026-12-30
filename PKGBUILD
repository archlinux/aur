# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lerd-bin
pkgver=2.0.3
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
sha256sums_x86_64=('0ff6f21a15c5da8cf1cf4b0fa9162db3f1153062222e66eacf09f6f604b546f6')
sha256sums_aarch64=('66c4d65da9da610227751a41fa5103758823039d077d2e2cc8b816e4c91884f3')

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
