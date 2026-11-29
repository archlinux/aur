# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from Hy4 flash Free.
pkgname=wine-wow64-clang-v3-bin
pkgver=11.23
pkgrel=1
pkgdesc="Argonforge Clang-built Wine (64-bit) for x86-64-v3 (prebuilt)"
arch=('x86_64')
url="https://github.com/argonforge/wine-builds"
license=('MIT')
depends=('vulkan-icd-loader' 'sdl2' 'sdl2_ttf' 'libpng' 'libjpeg-turbo' 'fontconfig' 'freetype2' 'gettext' 'libx11' 'libxcb' 'libxext' 'libxrandr' 'libxdamage' 'libxss' 'libxxf86vm' 'openal' 'alsa-lib' 'libcups' 'libgphoto2' 'libgpg-error' 'util-linux')
options=('!strip')
source=("wine-11.23-wow64-x86-64-v3.tar.xz::https://github.com/argonforge/wine-builds/releases/download/v11.23/wine-11.23-wow64-x86-64-v3.tar.xz")
sha256sums=("a35d512f304cc6e2f7125811692b6f49eb7af37d5911adb2f5ea8a0db8fadac1")
package() {
  cd "${srcdir}"
  bsdtar xf wine-11.23-wow64-x86-64-v3.tar.xz -C "${pkgdir}"
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
