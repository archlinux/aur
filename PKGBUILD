# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pepe-bin
pkgver=0.64.0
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
sha256sums_x86_64=('d69c3da6dc95260a3babccc4fd5a65741689b4eeabec0c381769aa4921c3650b')
sha256sums_aarch64=('e445fd361ea23b801ae7bb3c7fc406a9fbeaec6611c2930113569d03dc53028a')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pepe-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="pepe-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/pepe" "${pkgdir}/usr/bin/pepe"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
