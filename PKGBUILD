# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tgv-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="A terminal genome browser with Vim-style navigation"
arch=('x86_64' 'aarch64')
depends=('glibc' 'libgcc' 'libglvnd' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'wayland')
url="https://github.com/zeqianli/tgv"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/zeqianli/tgv/v${pkgver}/LICENSE.md")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/tgv-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/tgv-aarch64-unknown-linux-gnu.tar.xz")
sha256sums=('840dd0ca931d843d95d19d61d1b54d1b8b1f9ec9ebfc4239f68ac1867a29b7b3')
sha256sums_x86_64=('e30763941288828340682cc09199896cde01d836e48c132a8b1296a74fc62659')
sha256sums_aarch64=('ee116adbc6265e115c6708dde3ddd373b51059c444443a53b39d82e1c153110c')

package() {
  cd "tgv-${CARCH}-unknown-linux-gnu"
  install -Dm755 tgv tgv-gui -t "${pkgdir}/usr/bin"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
