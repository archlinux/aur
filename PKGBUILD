# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=catchlight-bin
pkgver=0.13.0
pkgrel=1
pkgdesc="Realtime 2.5D character animation editor"
arch=('x86_64' 'aarch64')
url="https://github.com/hyperlogue/catchlight"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/catchlight-editor-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/catchlight-editor-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('719becddf3c0a24b29dad8f22d64ed048edcec62b4f989086ed7db58e85b7cd5')
sha256sums_aarch64=('3139de395442813d8cbd8f6774080c273830abf81b5a0a8480d53cd33b837afb')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="catchlight-editor-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="catchlight-editor-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/catchlight-editor" "${pkgdir}/usr/bin/catchlight-editor"
  install -Dm644 "${_dir}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
