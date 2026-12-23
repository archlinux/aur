# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cadmpeg-bin
pkgver=0.7.13
pkgrel=1
pkgdesc="Convert between CAD formats"
arch=('x86_64' 'aarch64')
url="https://github.com/cadmpeg/cadmpeg"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/cadmpeg-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/cadmpeg-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('071c702a7d84800e2c1d041a6d7a2cb6f57d062d602d7ccc81766113a9e37b74')
sha256sums_aarch64=('557a0f85cb7d72a9b63f7d580de20142295a80dbf1653412c544c989939984cd')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="cadmpeg-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="cadmpeg-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/cadmpeg" "${pkgdir}/usr/bin/cadmpeg"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-docs" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
