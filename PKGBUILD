# Maintainer: patcito
pkgname=regina-app-bin
pkgver=0.1.22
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
source=("https://github.com/patcito/regina/releases/download/v0.1.22/${_asset}")
sha256sums=('6d05505948a22aacf3735a0ad38190b51581febf04064f6dd470ec76a7e8754b')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
