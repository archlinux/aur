# Maintainer: reisub <re1sub@proton.me>

pkgname=gravecord-nightly-bin
_pkgname=gravecord
pkgver=0.7.2.nightly.202612291651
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
conflicts=(gravecord gravecord-bin gravecord-git)
options=(!strip !debug)
# Upstream keeps only the last three nightly builds, so this pin must be
# refreshed manually whenever a newer nightly is pushed. Derive the asset name
# from the nightly release name with '-nightly.' -> '.nightly.' and take the
# sha256 from the GitHub release API asset .digest. No scheduled updater.
_archive="$_pkgname-$pkgver-1-x86_64.pkg.tar.zst"
source=("$_archive::$url/releases/download/nightly/$_archive")
noextract=("$_archive")
sha256sums=('6c5e1a54a9aa25dae667db79f984b84f9c375bfe68218f8990dfdba7c52b28b8')

package() {
  bsdtar --no-same-owner -xf "$_archive" -C "$pkgdir" usr
  local upstream_lic="$pkgdir/usr/share/licenses/$_pkgname"
  local pkg_lic="$pkgdir/usr/share/licenses/$pkgname"
  if [[ -d "$upstream_lic" && "$upstream_lic" != "$pkg_lic" ]]; then
    mv "$upstream_lic" "$pkg_lic"
  fi
  if [[ ! -f "$pkg_lic/LICENSE" ]]; then
    printf 'ERROR: LICENSE not found in %s\n' "$_archive" >&2
    return 1
  fi
}
