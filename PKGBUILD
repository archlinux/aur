# Maintainer: patcito
pkgname=regina-app-bin
pkgver=0.1.24
pkgrel=1
pkgdesc="Regina desktop terminal and coding-agent workspace (herdr-app, prebuilt binary)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
depends=(
  'glibc'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
  'vulkan-icd-loader'
  'fontconfig'
  'freetype2'
  'hicolor-icon-theme'
)
optdepends=(
  'regina-core: local persistent terminal daemon (herdr-core / hc)'
)
provides=('regina-app' 'herdr-app')
conflicts=('regina-app' 'herdr-app')

_asset="regina-app-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.24/${_asset}")
sha256sums=('d146cb2b31615f406a64b3578b571c58df523c2bfeba4361e22c773ecec2c451')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
