# Maintainer: Jahroots <jahroots972@gmail.com>
pkgname=jetfish-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='GPU-accelerated terminal emulator (jet.fish)'
arch=('x86_64')
url='https://github.com/pindash-io/jet.fish'
license=('(Apache-2.0 OR MIT) AND OFL-1.1')
# The Wayland, X11, EGL and Vulkan libraries are loaded with dlopen.
depends=(
  'fontconfig'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libglvnd'
  'libx11'
  'libxcb'
  'libxfixes'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=('vulkan-driver: Vulkan rendering')
provides=('jetfish')
conflicts=('jetfish')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/jetfish-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('238afd8b54c1ed0a601462e8abf44eabcb314e8bf485a0c69acbe5cd7b587f9a')

package() {
  install -Dm755 usr/bin/jetfish -t "$pkgdir/usr/bin/"
  install -d "$pkgdir/usr/share"
  cp -r --no-preserve=ownership usr/share/{applications,icons} "$pkgdir/usr/share/"
  install -Dm644 usr/lib/jetfish/LICENSE-* -t "$pkgdir/usr/share/licenses/$pkgname/"
}
