# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sql_exporter-bin
pkgver=0.25.0
pkgrel=1
pkgdesc="Database-agnostic SQL exporter for Prometheus"
arch=('x86_64' 'aarch64')
url="https://github.com/burningalchemist/sql_exporter"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/sql_exporter-${pkgver}.linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/sql_exporter-${pkgver}.linux-arm64.tar.gz")
sha256sums_x86_64=('de10ce02775b3dc8e208840a0dc8d6d87774d6562ecf19aa03663c2616058c03')
sha256sums_aarch64=('02ac210669845ea7253ac5eb0f90c4ab8c430ff6668d4ac2fa38f02c4204a691')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="sql_exporter-${pkgver}.linux-amd64" ;;
    aarch64) _dir="sql_exporter-${pkgver}.linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/sql_exporter" "${pkgdir}/usr/bin/sql_exporter"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
