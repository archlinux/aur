# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=chaitin-cli-bin
pkgver=2612.0.2
pkgrel=1
pkgdesc="Command-line interface for Chaitin security products"
arch=('x86_64' 'aarch64')
url="https://github.com/chaitin/chaitin-cli"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/chaitin-cli_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/chaitin-cli_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('8d5f4742bede9c15ba96a9dbfb114209766b8c617147a305e69391467e5f3ca2')
sha256sums_aarch64=('17115ed093d5953388dfeca082e9348c8a1a090f9cf5b099e0bd0c26f5729357')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="chaitin-cli_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="chaitin-cli_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/chaitin-cli" "${pkgdir}/usr/bin/chaitin-cli"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
