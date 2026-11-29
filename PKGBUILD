# Maintainer: patcito
pkgname=regina-app-bin
pkgver=0.1.26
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
source=("https://github.com/patcito/regina/releases/download/v0.1.26/${_asset}")
sha256sums=('1d53a6d5dc800b425144270a1b5575f2882f35b583e2e6b9e1b63c4e72bbca26')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
