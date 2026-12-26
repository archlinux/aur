# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tailsocks-bin
pkgver=1.9.0
pkgrel=1
pkgdesc="Route traffic through Tailscale exit nodes using a local SOCKS5 proxy"
arch=('x86_64' 'aarch64')
url="https://github.com/ItalyPaleAle/tailsocks"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tailsocks-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tailsocks-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('6037267cba84e13573b06b3553617a907ced71b835fb75377102833f7ab1ba88')
sha256sums_aarch64=('78514e21c369bf802488f44e01bd22e1d40385f4547979faa234d42509b37554')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="tailsocks-${pkgver}-linux-amd64" ;;
    aarch64) _dir="tailsocks-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/tailsocks" "${pkgdir}/usr/bin/tailsocks"
  install -Dm644 "${_dir}/LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
