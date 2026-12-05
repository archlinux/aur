# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=formualizer-bin
pkgver=0.17.0
pkgrel=1
pkgdesc="Embeddable spreadsheet engine that parses and evaluates Excel workbooks"
arch=('x86_64' 'aarch64')
url="https://github.com/PSU3D0/formualizer"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/formualizer-cli-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/formualizer-cli-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('dfc47050028aea9b8849d2cd89acd84db5579fac4981d7570b136b576c5b6fc3')
sha256sums_aarch64=('03dbd9a06d7fa52e389600ab7c665537726e01606d1e613c8d84fbcf378cf61e')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="formualizer-cli-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="formualizer-cli-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/formualizer" "${pkgdir}/usr/bin/formualizer"
  install -Dm644 "${_dir}/LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
