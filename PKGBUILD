# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rutis-bin
pkgver=0.26.0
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
sha256sums_x86_64=('7435be308c2d6dbe7d11cc4729c8e6386876ce97df466e9c67b18476c0c4af98')
sha256sums_aarch64=('600fcf1b9d633a6bc055685fed8d8de5de87d94809901038829a1104118bba8f')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rutis-host-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="rutis-host-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/rutis-host" "${pkgdir}/usr/bin/rutis-host"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
