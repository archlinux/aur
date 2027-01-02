# Maintainer: Jahroots <jahroots972@gmail.com>
# Unofficial package of the official files. Follows the newest release that has
# Linux files: the release candidates, as long as Arke for Linux is in preview.
pkgname=arke-rc-bin
_tag=0.16.0-rc.2
pkgver=${_tag/-/}
pkgrel=1
pkgdesc='GPU-rendered file manager written in Rust (release candidates, unofficial package)'
arch=('x86_64')
url='https://github.com/Koimsurai/Arke'
license=('AGPL-3.0-only')
# Wayland, Vulkan, EGL and libarchive are loaded with dlopen.
depends=(
  'glibc'
  'hicolor-icon-theme'
  'libarchive'
  'libgcc'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'vulkan-driver: GPU rendering'
  'libglvnd: rendering through EGL where Vulkan is missing'
  'gst-plugins-base: playing videos in Quick Look'
  'gst-plugins-good: playing more kinds of video'
  'gst-libav: playing more kinds of video (H.264, H.265...)'
  'polkit: changing files as administrator'
)
provides=("arke=$pkgver")
conflicts=('arke')
options=('!strip' '!debug')
source=("$url/releases/download/v$_tag/arke-$_tag-linux-x86_64.pkg.tar.zst")
sha256sums=('514bda37c9170eb4ff1d734ead3c75bd442089144be57539a169e8f5051ebcbd')

package() {
  cp -r --no-preserve=ownership usr "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/arke" "$pkgdir/usr/share/licenses/$pkgname"
  # Arke then points at the AUR for updates instead of its own pacman repository.
  echo aur > "$pkgdir/usr/share/arke/packaged-by"
}
