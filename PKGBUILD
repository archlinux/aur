# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=respan-gateway-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Open-source LLM gateway"
arch=('x86_64' 'aarch64')
url="https://github.com/respanai/respan-gateway"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/respan-gateway-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/respan-gateway-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('076701553b2b0b39bd3c0bf6922c096c434b57f8571f2b8a80d781ec82612317')
sha256sums_aarch64=('ebb34c1a7a2db6ece73675ba7f0d2687086591f0312e064c9998b1b0941b2c7f')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="respan-gateway-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="respan-gateway-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/respan-gateway" "${pkgdir}/usr/bin/respan-gateway"
  install -Dm644 "${_dir}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
