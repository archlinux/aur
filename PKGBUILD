# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hdfs-bin
pkgver=2.11.0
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
sha256sums_x86_64=('717ef17c7c6c24103ea0c28e2a757f6c27cf29f9e03521f83eebf3ea44e6dca7')
sha256sums_aarch64=('a5877c835b4e1c4208655a663136397eae8d0e91964073ba46de9d1d8a5b1ddf')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="gohdfs-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="gohdfs-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/hdfs" "${pkgdir}/usr/bin/hdfs"
  install -Dm644 "${_dir}/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
