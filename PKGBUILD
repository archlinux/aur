# Maintainer: patcito
pkgbase=regina-app-bin
pkgname=('regina-app-bin' 'regina-app-bin-debug')
pkgver=0.1.82
pkgrel=1
arch=('x86_64')
url="https://github.com/patcito/regina"
license=('Apache-2.0')
options=('!strip' '!debug')
_asset="regina-app-${pkgver}-1-x86_64.pkg.tar.zst"
_debug_asset="regina-exact-linux-x86_64-debug-${pkgver}.tar.gz"
source=(
  "https://github.com/patcito/regina/releases/download/v0.1.82/${_asset}"
  "${_debug_asset}::https://github.com/patcito/regina/releases/download/v0.1.82/regina-exact-linux-x86_64-debug.tar.gz"
)
sha256sums=(
  'da7109ab560a12aa1566e36e683fdadc52ad7740e778f7014b52621baa301705'
  '91d80d16bc204f408a2f22f2f1f23e804bf804f671006d231416d87a98fa886c'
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
