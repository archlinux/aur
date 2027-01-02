# Maintainer: reisub <re1sub@proton.me>

pkgname=gravecord-nightly-bin
_pkgname=gravecord
pkgver=0.8.0.nightly.202701021428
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
conflicts=(gravecord gravecord-bin gravecord-git)
options=(!strip !debug)
# Upstream rotates the last 12 nightly builds and publishes each under a versioned
# filename, so pkgver here is only the AUR baseline. makepkg downloads source=
# before calling pkgver(), so the static release JSON endpoint is the source;
# pkgver() and prepare() then resolve the current asset and verify it against
# GitHub's own .digest. No scheduled updater.
makedepends=('jq')
source=("release.json::https://api.github.com/repos/LoreanXavier/gravecord/releases/tags/nightly")
sha256sums=('SKIP')

pkgver() {
  jq -r '.name | sub("-nightly\\."; ".nightly.")' "$srcdir/release.json"
}

prepare() {
  cd "$srcdir"
  # makepkg calls prepare() before pkgver(), so resolve the version from release.json here.
  local version archive info
  version=$(jq -r '.name | sub("-nightly\\."; ".nightly.")' release.json)
  archive="$_pkgname-$version-1-x86_64.pkg.tar.zst"
  mapfile -t info < <(jq -r --arg want "$archive" \
    '.assets[] | select(.name == $want) | .browser_download_url, (.digest | sub("^sha256:"; ""))' \
    release.json)
  : "${info[0]:?ERROR: nightly asset $archive not found in release.json}"
  : "${info[1]:?ERROR: missing sha256 digest for $archive}"
  curl -fsSL -o "$archive" "${info[0]}"
  printf '%s  %s\n' "${info[1]}" "$archive" | sha256sum -c -
}

package() {
  local archive="$_pkgname-$pkgver-1-x86_64.pkg.tar.zst"
  bsdtar --no-same-owner -xf "$srcdir/$archive" -C "$pkgdir" usr
  local upstream_lic="$pkgdir/usr/share/licenses/$_pkgname"
  local pkg_lic="$pkgdir/usr/share/licenses/$pkgname"
  if [[ -d "$upstream_lic" && "$upstream_lic" != "$pkg_lic" ]]; then
    mv "$upstream_lic" "$pkg_lic"
  fi
  if [[ ! -f "$pkg_lic/LICENSE" ]]; then
    printf 'ERROR: LICENSE not found in %s\n' "$archive" >&2
    return 1
  fi
}
