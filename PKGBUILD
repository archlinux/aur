# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=merry-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Lightweight terminal coding agent with a CLI and TUI"
arch=('x86_64' 'aarch64')
url="https://github.com/locez/merry"
license=('MIT OR Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/merry-v${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/merry-v${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('62d15a4f023d0128404730e2fb91e8d95891594efdfd3912479f17df34a99bf3')
sha256sums_aarch64=('8b74edd113e4ded50986d31cb5b5d8be8328d40a92bb6d7a493bdcc9591d1d0c')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="merry-v${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="merry-v${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/merry" "${pkgdir}/usr/bin/merry"
  install -Dm644 "${_dir}/LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
