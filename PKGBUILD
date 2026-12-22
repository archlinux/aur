# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wado-bin
pkgver=0.0.56
pkgrel=1
pkgdesc="Wado programming language"
arch=('x86_64' 'aarch64')
url="https://github.com/wado-lang/wado"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/wado-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/wado-linux-aarch64.tar.gz")
sha256sums_x86_64=('a32eaa5ef5f4f0f7bbb7065bd932fc4fd290d0945e7f6bc358cb9a55f5d6fb18')
sha256sums_aarch64=('f6006d12270c27040e221e9fa973cefa0fc5f80695b35097b2f58ea7654d732f')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="wado-linux-x86_64" ;;
    aarch64) _dir="wado-linux-aarch64" ;;
  esac
  install -Dm755 "${_dir}/wado" "${pkgdir}/usr/bin/wado"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
