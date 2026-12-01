# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=catchlight-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="Realtime 2.5D character animation editor"
arch=('x86_64' 'aarch64')
url="https://github.com/hyperlogue/catchlight"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/catchlight-editor-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/catchlight-editor-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('5cf39b3878d10bb6c043a98f42f0266b39bfc0a480abd0d70b733b2d21bef742')
sha256sums_aarch64=('8475bae47abfa93cb43ddf6ccc6ae26df92ce0dbe23c49fe31fbbae220a80cac')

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
