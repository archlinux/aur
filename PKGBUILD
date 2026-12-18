# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=btcd-bin
pkgver=0.28.0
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
sha256sums_x86_64=('2a0441ac1d9e57da24a5075072298e2907e298c44a788a61053dd84bef057604')
sha256sums_aarch64=('73fe02aeab68ff557bb0173a0c70b4be2e6628207fc6dc06443e8f57bdb89bb4')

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
