# Maintainer: patcito
pkgname=regina-app-bin
pkgver=0.1.33
pkgrel=1
pkgdesc="Regina desktop terminal for herdr-core hosts (Exact build; replaces the herdr-app GPUI app, which is no longer packaged)"
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
depends=(
  'glibc'
  'wayland'
  'libxkbcommon'
  'vulkan-icd-loader'
  'hicolor-icon-theme'
)
optdepends=(
  'wl-clipboard: system clipboard copy and paste in the terminal'
  'vulkan-swrast: software Vulkan for machines without a GPU driver'
  'regina-core: local persistent terminal daemon (herdr-core / rgn)'
)
provides=('regina-app' 'herdr-app')
conflicts=('regina-app' 'herdr-app')
options=('!strip' '!debug')
_asset="regina-app-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.33/${_asset}")
sha256sums=('d6a3ca882e4d2db0a3b742ca602bb0e395fa4cd6ab5fd852478c29b75e4a1498')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
