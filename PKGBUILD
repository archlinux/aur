# Maintainer: patcito
pkgbase=regina-app-bin
pkgname=('regina-app-bin' 'regina-app-bin-debug')
pkgver=0.1.75
pkgrel=1
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
_asset="regina-app-${pkgver}-1-x86_64.pkg.tar.zst"
_debug_asset="regina-exact-linux-x86_64-debug-${pkgver}.tar.gz"
source=(
  "https://github.com/patcito/regina/releases/download/v0.1.75/${_asset}"
  "${_debug_asset}::https://github.com/patcito/regina/releases/download/v0.1.75/regina-exact-linux-x86_64-debug.tar.gz"
)
sha256sums=(
  '0d2c111cdb643502951a2ea21153ee1776f2de1e3776abefe958a41a53330955'
  'b7e65eeeada37e656a03a991ab39d45e4a7087a223bad2cee653063dbc6da9c4'
)
noextract=("${_asset}" "${_debug_asset}")

package_regina-app-bin() {
  pkgdesc="Regina desktop terminal for regina-core hosts (Exact build)"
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
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" usr
}

package_regina-app-bin-debug() {
  pkgdesc="Detached debug symbols for regina-app-bin (gdb, perf, eu-stack)"
  depends=("regina-app-bin=${pkgver}")
  bsdtar -xf "${srcdir}/${_debug_asset}" -C "${pkgdir}" usr
}
