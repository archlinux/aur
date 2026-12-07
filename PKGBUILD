# Maintainer: patcito
pkgname=regina-app-bin
pkgver=0.1.47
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
source=("https://github.com/patcito/regina/releases/download/v0.1.47/${_asset}")
sha256sums=('e0a44ea829e6bc429ef1d37219b19229cb32311a1a420bd61eb56cf43f27ee82')
noextract=("${_asset}")

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}
