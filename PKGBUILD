# Maintainer: reisub <re1sub@proton.me>

pkgname=gravecord-bin
pkgver=0.8.0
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
  ttf-font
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
sha256sums=('3b070d6af5c214fc22ce64fe5011f85569b4f1d2f5495755e1cce90df1aba24f')

package() {
  bsdtar --no-same-owner -xf "$_archive" -C "$pkgdir" usr
  local upstream_lic="$pkgdir/usr/share/licenses/gravecord"
  local pkg_lic="$pkgdir/usr/share/licenses/$pkgname"
  if [[ -d "$upstream_lic" && "$upstream_lic" != "$pkg_lic" ]]; then
    mv "$upstream_lic" "$pkg_lic"
  fi
  if [[ ! -f "$pkg_lic/LICENSE" ]]; then
    printf 'ERROR: LICENSE not found in %s\n' "$_archive" >&2
    return 1
  fi
}
