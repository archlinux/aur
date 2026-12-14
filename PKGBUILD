# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lerd-bin
pkgver=2.0.1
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
sha256sums_x86_64=('b7ba58d0fff645c4e1e4f9701aedb2ba8b606626b5e6d65d83eeeedf263f36d5')
sha256sums_aarch64=('02262c925dfe930326d3a5579efb22637361794d0af861c1ee355855275d74c5')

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
