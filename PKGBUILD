# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pysentry-bin
pkgver=0.5.1
pkgrel=1
pkgdesc="Scan Python dependencies for known vulnerabilities"
arch=('x86_64' 'aarch64')
url="https://github.com/nyudenkov/pysentry"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pysentry-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pysentry-linux-arm64.tar.gz")
sha256sums_x86_64=('ffc9bace0ff0c4b265588d428b2c326b37c5aea65323439fa6feebcf2c141b81')
sha256sums_aarch64=('ac67c904814b02ad2604314c0be412db7b49690047295323d776bee1f519ed86')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pysentry-linux-x64" ;;
    aarch64) _dir="pysentry-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/pysentry" "${pkgdir}/usr/bin/pysentry"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
