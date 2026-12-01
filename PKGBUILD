# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=shoulder-bin
pkgver=0.3.2
pkgrel=1
pkgdesc="TUI showing what AI coding agents are doing"
arch=('x86_64' 'aarch64')
url="https://github.com/bjarneo/shoulder"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/shoulder-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/shoulder-linux-arm64.tar.gz")
sha256sums_x86_64=('6b618af27abdc72b3c54f1ecc34687beed87902ccd8039bd74955ff7d8793d58')
sha256sums_aarch64=('8931234663756dc249d9ffe8093a09f1e7908fb5c2f0d37c3b41bc04db1ede98')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="shoulder-linux-amd64" ;;
    aarch64) _dir="shoulder-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/shoulder" "${pkgdir}/usr/bin/shoulder"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
