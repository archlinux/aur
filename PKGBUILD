# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rutis-bin
pkgver=0.25.2
pkgrel=1
pkgdesc="Plugin runtime where AI agents write and hot-reload their own plugins"
arch=('x86_64' 'aarch64')
url="https://github.com/arcships/rutis"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rutis-host-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rutis-host-${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('a783e77d21b54d72ecdc506880ce2937d4397bc6c8dcdc45796b901e15407307')
sha256sums_aarch64=('9be73a71561d25314e80ed0c6a23f0fa159d2b281fab21cd05ee3827b67c4fae')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rutis-host-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="rutis-host-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/rutis-host" "${pkgdir}/usr/bin/rutis-host"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
