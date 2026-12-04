# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=phpfpm_exporter-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Prometheus exporter for PHP-FPM"
arch=('x86_64' 'aarch64')
url="https://github.com/lusitaniae/phpfpm_exporter"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/phpfpm_exporter-${pkgver}.linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/phpfpm_exporter-${pkgver}.linux-arm64.tar.gz")
sha256sums_x86_64=('1d1e19afdadb0a40840e0212beb83d67dec4a74d77e9cfb27c4bb33bf652ca3f')
sha256sums_aarch64=('1f55c9b179ddfc650c715f2ace30e23365303a68a33ae781ec6b6d28a1f0d508')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="phpfpm_exporter-${pkgver}.linux-amd64" ;;
    aarch64) _dir="phpfpm_exporter-${pkgver}.linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/phpfpm_exporter" "${pkgdir}/usr/bin/phpfpm_exporter"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
