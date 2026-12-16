# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ecs_exporter-bin
pkgver=0.7.1
pkgrel=1
pkgdesc="Prometheus exporter for Amazon ECS"
arch=('x86_64' 'aarch64')
url="https://github.com/prometheus-community/ecs_exporter"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ecs_exporter-${pkgver}.linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ecs_exporter-${pkgver}.linux-arm64.tar.gz")
sha256sums_x86_64=('cc677da05ba7ee309df6005036afa768e75d4a941b97bb7a39eaaef01e93080c')
sha256sums_aarch64=('b0654223607e822723352909cc553c55a0aa9a9d141e36a82de51cbb1dd6e9eb')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="ecs_exporter-${pkgver}.linux-amd64" ;;
    aarch64) _dir="ecs_exporter-${pkgver}.linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/ecs_exporter" "${pkgdir}/usr/bin/ecs_exporter"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
