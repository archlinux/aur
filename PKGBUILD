# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=govctl-bin
pkgver=0.23.0
pkgrel=1
pkgdesc="Governance harness for AI coding"
arch=('x86_64' 'aarch64')
url="https://github.com/govctl-org/govctl"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/govctl-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/govctl-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('206cd1713addedb7c2a181ce857d09b60fc43bf9cf3fda07e9d3dccaa0324d0b')
sha256sums_aarch64=('a3f34ca937c7547240953535d1f4daef00684708905da47bfa49027f7a1fa073')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="govctl-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="govctl-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/govctl" "${pkgdir}/usr/bin/govctl"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
