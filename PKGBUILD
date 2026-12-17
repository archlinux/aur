# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mongodb_exporter-bin
pkgver=0.56.0
pkgrel=1
pkgdesc="Prometheus exporter for MongoDB"
arch=('x86_64' 'aarch64')
url="https://github.com/percona/mongodb_exporter"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mongodb_exporter-${pkgver}.linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mongodb_exporter-${pkgver}.linux-arm64.tar.gz")
sha256sums_x86_64=('f7d69436ce9170b30a1d2699ac1bf472bb38fbdbaad293fe1c3c4dc36db20155')
sha256sums_aarch64=('e92a092ddf7fca852d23f3604ab0876ce97e855e0d35c1866fc757fca152b069')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="mongodb_exporter-${pkgver}.linux-amd64" ;;
    aarch64) _dir="mongodb_exporter-${pkgver}.linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/mongodb_exporter" "${pkgdir}/usr/bin/mongodb_exporter"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
