# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pepe-bin
pkgver=0.66.0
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
sha256sums_x86_64=('7289a67549fb2fdae3c56e80b2660b1eeb682de1e4392f9a55ad25455bd639d8')
sha256sums_aarch64=('aeb781d227920366ee963d1c31287633999bc49b94d195e53a46dc18a25ed2a7')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pepe-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="pepe-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/pepe" "${pkgdir}/usr/bin/pepe"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
