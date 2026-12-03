# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=stackdriver_exporter-bin
pkgver=0.20.0
pkgrel=1
pkgdesc="Prometheus exporter for Google Stackdriver"
arch=('x86_64' 'aarch64')
url="https://github.com/prometheus-community/stackdriver_exporter"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/stackdriver_exporter-${pkgver}.linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/stackdriver_exporter-${pkgver}.linux-arm64.tar.gz")
sha256sums_x86_64=('1bbd1454e555bbd478597e0697d98db34f4b9aa27ce34d9d7ede3e7186277d04')
sha256sums_aarch64=('f69e75a5952227f7d44b4dc5e4f0340d921b8b8fe7f7d14b7849bdec928392b9')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="stackdriver_exporter-${pkgver}.linux-amd64" ;;
    aarch64) _dir="stackdriver_exporter-${pkgver}.linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/stackdriver_exporter" "${pkgdir}/usr/bin/stackdriver_exporter"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
