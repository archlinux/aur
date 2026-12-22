# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=splitrail-bin
pkgver=3.13.3
pkgrel=1
pkgdesc="Real-time token usage and cost tracker for AI coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/Piebald-AI/splitrail"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/splitrail-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/splitrail-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('1b48dcd824070c989fa197ff266f2c47ee72baa6419c7510515a366f790034a3')
sha256sums_aarch64=('57323aabc480b6f2795e9d19018d27b4903d7e80403e62d975d9de92bdaaa67f')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="splitrail-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="splitrail-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/splitrail" "${pkgdir}/usr/bin/splitrail"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
