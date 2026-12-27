# Maintainer: reisub <re1sub@proton.me>

pkgname=gravecord-bin
pkgver=0.7.0
pkgrel=1
pkgdesc='Unofficial native Discord client written in Rust on GPUI (binary release)'
arch=(x86_64)
url='https://github.com/LoreanXavier/gravecord'
license=(GPL-3.0-or-later)
depends=(
  alsa-lib
  dbus
  fontconfig
  freetype2
  gcc-libs
  glib2
  glibc
  gst-libav
  gst-plugin-pipewire
  gst-plugin-va
  gst-plugins-base
  gst-plugins-base-libs
  gstreamer
  hicolor-icon-theme
  libpulse
  libxcb
  libxkbcommon
  libxkbcommon-x11
  speech-dispatcher
  vulkan-driver
  vulkan-icd-loader
  wayland
  xdg-desktop-portal
  zlib
)
optdepends=(
  'gst-plugins-bad: hardware H.264 encoding on NVIDIA graphics (NVENC), or through Vulkan Video'
  'hunspell-en_us: spell checking in English (or another hunspell dictionary)'
)
provides=(gravecord)
conflicts=(gravecord gravecord-nightly-bin gravecord-git)
options=(!strip !debug)
_archive="gravecord-$pkgver-1-x86_64.pkg.tar.zst"
source=("$_archive::$url/releases/download/v$pkgver/$_archive")
noextract=("$_archive")
sha256sums=('e73c8e4b15f393bd3acf59abeaac8faaf5f76394d7536a596819ad21c3d3c73c')

package() {
  bsdtar --no-same-owner -xf "$_archive" -C "$pkgdir" usr
  mv "$pkgdir/usr/share/licenses/gravecord" "$pkgdir/usr/share/licenses/$pkgname"
}
