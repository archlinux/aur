# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rutis-bin
pkgver=0.25.0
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
sha256sums_x86_64=('a20b0df245bdd8a6a364673688f339bd2e43d526e461c43004048d4939183be4')
sha256sums_aarch64=('ebe96a169cde7508cb5aa62456025d8c659e8a555498708470d313a03a491221')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rutis-host-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="rutis-host-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/rutis-host" "${pkgdir}/usr/bin/rutis-host"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
