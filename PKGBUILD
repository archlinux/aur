# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=splitrail-bin
pkgver=3.13.2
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
sha256sums_x86_64=('4d154988a8a361e4de4a8951c5b9ff6e56d64ff59fcc92358a225e2e7d2eb04e')
sha256sums_aarch64=('3350e4b596a0e79956ddd98c61b3c71cf9435fd19a9e864109237bae7bda9243')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="splitrail-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="splitrail-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/splitrail" "${pkgdir}/usr/bin/splitrail"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
