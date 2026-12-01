# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pepe-bin
pkgver=0.60.0
pkgrel=1
pkgdesc="Fast HTTP load testing tool with a live terminal dashboard"
arch=('x86_64' 'aarch64')
url="https://github.com/omarmhaimdat/pepe"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/pepe-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/pepe-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('aeac5357daacf5b6c4de0b8fc4e32ef5e38b6196c48f3b3199389382a3703a87')
sha256sums_aarch64=('4ec5741f3b0a874c8230c682f6236478f6291c5f95c260c7ccc3be1947884ea1')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pepe-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="pepe-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/pepe" "${pkgdir}/usr/bin/pepe"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
