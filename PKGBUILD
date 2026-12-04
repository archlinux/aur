# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=btcd-bin
pkgver=0.27.0
pkgrel=1
pkgdesc="An alternative full node bitcoin implementation written in Go (golang)"
arch=('x86_64' 'aarch64')
url="https://github.com/btcsuite/btcd"
license=('ISC')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/btcsuite/btcd/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/btcd-linux-amd64-v${pkgver}.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/btcd-linux-arm64-v${pkgver}.tar.gz")
sha256sums=('10db068dbe11e2b3d652a3d4ae3cdd7998b84b12cdefe3d8083a2b63c295c13f')
sha256sums_x86_64=('a783ad41811369df7d3d267cb5221aa1423aef8e32d43bf85787092194389173')
sha256sums_aarch64=('9e1f0f0a35e58919432cb8ec0a4ea5e1b03dec6af35cc089e8be0ab281ce869a')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="btcd-linux-amd64-v${pkgver}" ;;
    aarch64) _dir="btcd-linux-arm64-v${pkgver}" ;;
  esac
  install -Dm755 "${_dir}/btcd" "${pkgdir}/usr/bin/btcd"
  install -Dm755 "${_dir}/btcctl" "${pkgdir}/usr/bin/btcctl"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
