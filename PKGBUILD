# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pepe-bin
pkgver=0.66.1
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
sha256sums_x86_64=('7b420e8864ccebb11951a193c92156dae55c1542982c94993704cb0e588abc62')
sha256sums_aarch64=('4849bc2e6784b7d996476ee43ab0fd12460800b0388ba3cc4f0e4361034f56f0')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pepe-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="pepe-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/pepe" "${pkgdir}/usr/bin/pepe"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
