# Maintainer: reisub <re1sub@proton.me>

pkgname=gravecord-nightly-bin
_pkgname=gravecord
pkgver=0.6.1.nightly.202612211121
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
source=("$_pkgname-$pkgver-1-x86_64.pkg.tar.zst::$url/releases/download/nightly/${_pkgname}-${pkgver//-nightly./.nightly.}-1-x86_64.pkg.tar.zst")
sha256sums=('b1bb4c5798b1d7c0b7e441efab984f6b172490e451775eb9383a884ffc7f6fc3')

pkgver() {
  local release asset version
  release=$(curl -fsSL "https://api.github.com/repos/LoreanXavier/gravecord/releases/tags/nightly" | sed -n 's/.*"name"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -n1)
  if [[ -n $release ]]; then
    printf '%s\n' "${release//-nightly./.nightly.}"
    return
  fi

  asset=$(curl -fsSL "https://api.github.com/repos/LoreanXavier/gravecord/releases/tags/nightly" | sed -n 's/.*"name"[[:space:]]*:[[:space:]]*"\(gravecord-[^"]*-1-x86_64\.pkg\.tar\.zst\)".*/\1/p' | sort | tail -n1)
  version=${asset#gravecord-}
  version=${version%-1-x86_64.pkg.tar.zst}
  printf '%s\n' "$version"
}

package() {
  cp -a usr "$pkgdir/"
}
