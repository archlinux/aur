# Maintainer: patcito
pkgname=regina-app-bin
pkgver=0.1.29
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
  'regina-core: local persistent terminal daemon (herdr-core / rgn)'
)
provides=('regina-app' 'herdr-app')
conflicts=('regina-app' 'herdr-app')

_asset="regina-app-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.29/${_asset}")
sha256sums=('965db928e3506ca0407257953f5737f84d4b8a17f0ac87cf248e62d85da1158e')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
