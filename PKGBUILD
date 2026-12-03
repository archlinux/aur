# Maintainer: patcito
pkgname=regina-app-bin
pkgver=0.1.37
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
source=("https://github.com/patcito/regina/releases/download/v0.1.37/${_asset}")
sha256sums=('0f23198aec99e9aba95e420267202991f9e94eeb5ccedd06751197ce634fb976')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
