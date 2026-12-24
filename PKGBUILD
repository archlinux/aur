# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=sql_exporter-bin
pkgver=0.25.1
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
sha256sums_x86_64=('61a870f1269650e0419233c26ad5de632bce96ade47afb7614c5cb1b143c6611')
sha256sums_aarch64=('0425e6a472102d08324ee78c4240190bce7cc70de8077995397ffcb87bd68596')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="sql_exporter-${pkgver}.linux-amd64" ;;
    aarch64) _dir="sql_exporter-${pkgver}.linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/sql_exporter" "${pkgdir}/usr/bin/sql_exporter"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
