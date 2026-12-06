# Maintainer: patcito
pkgname=regina-app-bin
pkgver=0.1.43
pkgrel=1
pkgdesc="Regina desktop terminal for regina-core hosts (Exact build)"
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
  'regina-core: local persistent terminal daemon (regina-core / rgn)'
)
provides=('regina-app')
conflicts=('regina-app')
options=('!strip' '!debug')
_asset="regina-app-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/patcito/regina/releases/download/v0.1.43/${_asset}")
sha256sums=('dbb6458d3e5d7e05d21ed92946a9be2cf7a011bd52f251adaa5469b6ce6e47df')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
