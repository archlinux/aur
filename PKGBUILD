# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=formualizer-bin
pkgver=0.18.0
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
sha256sums_x86_64=('4733e0e60fd1ae65579832b7f234288363a19fbe00be7ff22015770f31427ec6')
sha256sums_aarch64=('bf4a99bbbee88717f73b16ef2c89c9f3525a477de3e3f2f2d6a5d4177f09b706')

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
