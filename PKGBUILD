# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=chaitin-cli-bin
pkgver=2611.0.2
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
sha256sums_x86_64=('0e43b2612a83402c0abfb25eee7192ec5437a0b155cc1a450c45711cce0d3422')
sha256sums_aarch64=('0b414147bc440c29a2b2529279fe70265d7ad999910103f86b0fcf5632fae5dd')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="chaitin-cli_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="chaitin-cli_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/chaitin-cli" "${pkgdir}/usr/bin/chaitin-cli"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
