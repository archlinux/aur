# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=luacad-bin
pkgver=1.3.0
pkgrel=1
pkgdesc="Parametric CAD modeling with Lua"
arch=('x86_64' 'aarch64')
url="https://github.com/ad-si/LuaCAD"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ad-si/LuaCAD/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/luacad-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/luacad-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('929b9d1d2d0ad759af439f53e25c039e9319df6aad3b46a2e08f14e37e1dfd32')
sha256sums_aarch64=('952d3354bd88efa35b0ad951c5fe3bc5870641f3472b6f44489971b6677924a8')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="luacad-${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="luacad-${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/luacad-studio" "${pkgdir}/usr/bin/luacad-studio"
  install -Dm755 "${_dir}/luacad" "${pkgdir}/usr/bin/luacad"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
