# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hdfs-bin
pkgver=2.14.0
pkgrel=1
pkgdesc="Native Go client and CLI for HDFS no JVM or Hadoop install required"
arch=('x86_64' 'aarch64')
url="https://github.com/colinmarc/hdfs"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gohdfs-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gohdfs-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('e4fb8b1259b3dc935cc40c1cc712adf62f7923d64d69e7b9b214ee6c3d42729c')
sha256sums_aarch64=('ae3b703106302fe8244db001e79025cd00ede4eef754b5cded21c440a290fd3c')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="gohdfs-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="gohdfs-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/hdfs" "${pkgdir}/usr/bin/hdfs"
  install -Dm644 "${_dir}/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
