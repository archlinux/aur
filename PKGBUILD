# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kafka_exporter-bin
pkgver=1.12.0
pkgrel=1
pkgdesc="Kafka exporter for Prometheus"
arch=('x86_64' 'aarch64')
url="https://github.com/danielqsj/kafka_exporter"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kafka_exporter-${pkgver}.linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kafka_exporter-${pkgver}.linux-arm64.tar.gz")
sha256sums_x86_64=('4993aeeeec4626b8460621d32b221d7d5247c570f1943ebb1e66dcb90645dff7')
sha256sums_aarch64=('7607a7a4c7280e86d380858f4158e24777d56707981cb677fc28ac5d8620d864')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="kafka_exporter-${pkgver}.linux-amd64" ;;
    aarch64) _dir="kafka_exporter-${pkgver}.linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/kafka_exporter" "${pkgdir}/usr/bin/kafka_exporter"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
