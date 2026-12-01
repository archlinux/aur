# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=next-socks5-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Lightweight SOCKS5 server with TUI dashboard"
arch=('x86_64' 'aarch64')
url="https://github.com/zingerlittlebee/next-socks5"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/next-socks5-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/next-socks5-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('890566dd5750ada1f85b74ce1389fc6e365fd45071ab0ca7e2d61d7e1b7865fe')
sha256sums_aarch64=('05f8389b9be41246e1a740854c487b78ad41c79035516f6507f9c174ba911abb')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="next-socks5-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="next-socks5-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/next-socks5" "${pkgdir}/usr/bin/next-socks5"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
