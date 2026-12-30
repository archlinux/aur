# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=catchlight-bin
pkgver=0.16.0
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
sha256sums_x86_64=('1c197a5a56a61314a0a7d7678a8b8897bf4d74a95dd3507f68fea9f1cfade6c4')
sha256sums_aarch64=('d0a845b045d13f50fded051387e65cf5964950089c9adc43e5fbba8b5411e789')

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
