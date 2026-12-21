# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hdfs-bin
pkgver=2.13.0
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
sha256sums_x86_64=('a5ef45257a81adca6d8baba891c64aec355f8f49f7c6b63ccb56c1e9a203285f')
sha256sums_aarch64=('9047bedf9e9cbc5aa0c74dadbca0d9e62aece3f5796f48423c9ce9a08da84260')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="gohdfs-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="gohdfs-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/hdfs" "${pkgdir}/usr/bin/hdfs"
  install -Dm644 "${_dir}/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
