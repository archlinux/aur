# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pgdash-bin
pkgver=1.14.1
pkgrel=1
pkgdesc="Command-line tool for sending PostgreSQL reports to pgdash.io"
arch=('x86_64' 'aarch64')
url="https://github.com/rapidloop/pgdash"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pgdash_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pgdash_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('14fac54d0e7d3088c92a3ae46fdb9a483654bbf38b58c25261712a8ce64ba918')
sha256sums_aarch64=('0c818690428d102e56278d67fdc1951725ac3a575b2cf9d06c9189efbfecd483')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pgdash_${pkgver}_linux_amd64" ;;
    aarch64) _dir="pgdash_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/pgdash" "${pkgdir}/usr/bin/pgdash"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
