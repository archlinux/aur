# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pgdash-bin
pkgver=1.15.0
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
sha256sums_x86_64=('ef65bfc73ab17478c0b34e02253f02351dedc4afcb9e12f0f0ce8ddcdc7066b7')
sha256sums_aarch64=('70b9b8b9f9ba6b2fec7da5f6f4dc80588788cabeca04a32b8a35b07b3a75dfa6')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pgdash_${pkgver}_linux_amd64" ;;
    aarch64) _dir="pgdash_${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/pgdash" "${pkgdir}/usr/bin/pgdash"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
