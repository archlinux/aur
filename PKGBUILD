# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rutis-bin
pkgver=0.25.1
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
sha256sums_x86_64=('1492b2ae6f857991547c67fc16c3cea1f150330d501dd76336f9b6d7856a2676')
sha256sums_aarch64=('2df52247b8daa35f45e853221271915505d150a4e4a855a1d2485ce70188c173')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rutis-host-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="rutis-host-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/rutis-host" "${pkgdir}/usr/bin/rutis-host"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
