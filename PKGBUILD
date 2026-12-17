# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pgmetrics-bin
pkgver=1.20.0
pkgrel=1
pkgdesc="Collect and display statistics from a running PostgreSQL server"
arch=('x86_64' 'aarch64')
url="https://github.com/rapidloop/pgmetrics"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pgmetrics_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pgmetrics_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('00dc95b1fdb8cbb5407c0a5ceec58d55d673e8661060404b6c29015e73608713')
sha256sums_aarch64=('dd6e07586f291bb61ad3a3f62e1d8535ae1fef73f68190aaf5523192737a0688')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pgmetrics_${pkgver}_linux_amd64" ;;
    aarch64) _dir="pgmetrics_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/pgmetrics" "${pkgdir}/usr/bin/pgmetrics"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
