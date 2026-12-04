# Maintainer: patcito
pkgname=regina-app-bin
pkgver=0.1.39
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
source=("https://github.com/patcito/regina/releases/download/v0.1.39/${_asset}")
sha256sums=('d8f9bdbb68a42eb94326a0a18b66a509a59ae7498cf92c832d4956ca8c875fd0')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
