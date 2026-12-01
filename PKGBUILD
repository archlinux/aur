# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=terminal-toys-bin
pkgver=0.9.0
pkgrel=1
pkgdesc="Screensavers for your terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/seebass22/terminal-toys"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/terminal-toys-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/terminal-toys-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('66410b06aad1a05f242b8a07e8e214658c26f364484e0cdc35ee5822566976d3')
sha256sums_aarch64=('a8e328c33ae2cc38bc805debe149dea9dbd26135441ae1f3c874caaa4f6ef4ae')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="terminal-toys-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="terminal-toys-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/terminal-toys" "${pkgdir}/usr/bin/terminal-toys"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
