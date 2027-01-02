# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pgmetrics-bin
pkgver=1.20.1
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
sha256sums_x86_64=('d9a9dd431caa65223eac6c80e9c5eafb8c5c4370b3500b781f0e9765292a762c')
sha256sums_aarch64=('19d9a62eec979d2ce6fa64e7058c8eec2ea9505e6b1a95febb4f212c0f1adbc4')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pgmetrics_${pkgver}_linux_amd64" ;;
    aarch64) _dir="pgmetrics_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/pgmetrics" "${pkgdir}/usr/bin/pgmetrics"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
