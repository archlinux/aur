# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hdfs-bin
pkgver=2.10.0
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
sha256sums_x86_64=('685ddc85482931ac3b0724452d9a7e1b67caa0885326786db09bcb8014d659cd')
sha256sums_aarch64=('b8881712419d0aab8acf27daed2618c65a9faef54b9abdecb87326005df093e8')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="gohdfs-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="gohdfs-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/hdfs" "${pkgdir}/usr/bin/hdfs"
  install -Dm644 "${_dir}/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
