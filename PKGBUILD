# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=catchlight-bin
pkgver=0.12.0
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
sha256sums_x86_64=('c720ef33223be79e63d516a667ee8ec7cc4349164a5c4bea0f256f2959fb9154')
sha256sums_aarch64=('a6e11dd489e0f1538f63b009b3ed4e824b37264a15382647e4ae62ffa0ae4385')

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
