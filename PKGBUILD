# Maintainer: patcito
pkgname=regina-app-bin
pkgver=0.1.58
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
source=("https://github.com/patcito/regina/releases/download/v0.1.58/${_asset}")
sha256sums=('3a9023f5f6faa0c0d780a1c9ae5e3e1bd10feda98a1b5ccd38af3ebd3d3ab316')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
