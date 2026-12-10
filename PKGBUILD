# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hdfs-bin
pkgver=2.12.0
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
sha256sums_x86_64=('77d3948b038b4c0c22c94604b14499d4003c31c8f387afa7b32f703a500cb3f5')
sha256sums_aarch64=('9ace68eaf4422437c24cc487267a002f915cc66bc1bbf4d42ab16849b5a846c3')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="gohdfs-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="gohdfs-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/hdfs" "${pkgdir}/usr/bin/hdfs"
  install -Dm644 "${_dir}/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
