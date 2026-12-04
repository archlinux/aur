# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=chaitin-cli-bin
pkgver=2612.0.1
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
sha256sums_x86_64=('972dbf6efc9279ae37f163b30ced96f06b8e74b5a535c793d1dd1b4b8e364dfe')
sha256sums_aarch64=('32b93cad879a1a483ce2fb77a157c36135b3fa47845c96ffbb8aa7c4a7472cb5')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="chaitin-cli_v${pkgver}_linux_amd64" ;;
    aarch64) _dir="chaitin-cli_v${pkgver}_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/chaitin-cli" "${pkgdir}/usr/bin/chaitin-cli"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
