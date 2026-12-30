# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tailsocks-bin
pkgver=1.9.1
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
sha256sums_x86_64=('67d07b5c7bacf8fa10d239ab99e1323f3ec7b5fe082af3a85ad244f39abeae1f')
sha256sums_aarch64=('83e460b314d4f42dd7ee2f6b962f66b5e890489a65fc06027adb34280b4939e1')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="tailsocks-${pkgver}-linux-amd64" ;;
    aarch64) _dir="tailsocks-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/tailsocks" "${pkgdir}/usr/bin/tailsocks"
  install -Dm644 "${_dir}/LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
