# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tmprl-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Temporal TUI that takes you from a history event to the code behind it"
arch=('x86_64' 'aarch64')
url="https://github.com/arisros/tmprl"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/tmprl-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/tmprl-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('3d3cc9f0c4d8313c968242a059e5a33de69c3b48e90c5ff83c5e0f7befe673b1')
sha256sums_aarch64=('0af0426558a878082456aa2ce7541c347ce5d3b2e43cc2e20809aecb34679b8c')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="tmprl-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="tmprl-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/tmprl" "${pkgdir}/usr/bin/tmprl"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
