# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tailsocks-bin
pkgver=1.8.0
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
sha256sums_x86_64=('a81f0225bc138c420bdd5f504df72326e290f10f5e9cccab8d11797abcbc286b')
sha256sums_aarch64=('532036acef73286b3359d5d3b71dc14c79e10040057e8c815274a2685e921ca7')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="tailsocks-${pkgver}-linux-amd64" ;;
    aarch64) _dir="tailsocks-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/tailsocks" "${pkgdir}/usr/bin/tailsocks"
  install -Dm644 "${_dir}/LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
