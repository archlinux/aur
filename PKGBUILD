# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tmprl-bin
pkgver=0.8.0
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
sha256sums_x86_64=('573125bda26171fd6f88b1b58babfe41b1cb07f627ff047bdfbb4eb42f829adf')
sha256sums_aarch64=('6ff512ecb3ced85b4bc0bfc13188c01bee5272c9bdbffcd92bdecc355677c126')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="tmprl-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="tmprl-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/tmprl" "${pkgdir}/usr/bin/tmprl"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
