# Maintainer: reisub <re1sub@proton.me>

pkgname=gravecord-nightly-bin
_pkgname=gravecord
pkgver=0.7.0.nightly.202612241855
pkgrel=1
pkgdesc='Unofficial native Discord client written in Rust on GPUI (nightly binary release)'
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
conflicts=(gravecord gravecord-bin)
options=(!strip !debug)
# Upstream keeps only the last three nightly builds, so this pin must be
# refreshed whenever a newer nightly is pushed.
_archive="$_pkgname-$pkgver-1-x86_64.pkg.tar.zst"
source=("$_archive::$url/releases/download/nightly/$_archive")
noextract=("$_archive")
sha256sums=('b06052e7c8552a495ee8d1b9e5a6de5e1478ae68823989f1969ae20ea0ec8c1b')

package() {
  bsdtar --no-same-owner -xf "$_archive" -C "$pkgdir" usr
  mv "$pkgdir/usr/share/licenses/$_pkgname" "$pkgdir/usr/share/licenses/$pkgname"
}
