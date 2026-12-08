# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=outrig-bin
pkgver=0.9.1
pkgrel=1
pkgdesc="Development-time observability for Go programs: logs, goroutines and watches"
arch=('x86_64' 'aarch64')
url="https://github.com/outrigdev/outrig"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/outrig_${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/outrig_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('88d530991d576187429a0f18baa3ff3e63f894d307e78e665ecad33dac4a64b3')
sha256sums_aarch64=('f3fc45b0bb664f12147a0f860ac2b8a3a0e5ea2ac403430273bd10ef5551df50')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="outrig_${pkgver}_Linux_x86_64" ;;
    aarch64) _dir="outrig_${pkgver}_Linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/outrig" "${pkgdir}/usr/bin/outrig"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
