# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=respan-gateway-bin
pkgver=0.3.0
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
sha256sums_x86_64=('deae974f5686cc3872abb7beb12fbdecbdc9a50ecd6db0a6c5401de5c2b09e1c')
sha256sums_aarch64=('4b4c68bd2ef78d2a0a3e274a945d7380f7ed859671f11956cca02aa5863437eb')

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
