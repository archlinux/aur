# Based on the AUR obs-studio-git and Arch extra/obs-studio recipes.
# Contributor: Benjamin Klettbach <b.klettbach@gmail.com>
# Contributor: Jonathan Steel <jsteel@archlinux.org>
# Contributor: ArcticVanguard <LideEmily at gmail dot com>
# Contributor: ledti <antergist at gmail dot com>
# Contributor: Dominik Kummer <devel@arkades.org>
# Arch packaging: Christian Heusel, Jonathan Grotelüschen, DeepChirp, Maciek Marciniak

_pkgname=obs-studio
pkgname=obs-studio-git2
pkgver=33.0.1.r58.g6b65810
pkgrel=1
pkgdesc="Free, open source software for live streaming and recording (Git)"
arch=('x86_64')
url="https://github.com/obsproject/obs-studio"
license=('GPL-2.0-only')
depends=(
  'alsa-lib' 'cef' 'curl' 'ffmpeg' 'fontconfig' 'freetype2' 'glib2'
  'glibc' 'hicolor-icon-theme' 'jack' 'jansson' 'libdatachannel' 'libdrm'
  'libfdk-aac' 'libgcc' 'libglvnd' 'libpipewire' 'libpulse' 'libstdc++'
  'libva' 'libvpl' 'libx11' 'libxcb' 'libxkbcommon' 'luajit' 'mbedtls3'
  'pciutils' 'python' 'qrcodegencpp-cmake' 'qt6-base' 'qt6-svg'
  'qt6-wayland' 'rnnoise' 'simde' 'speexdsp' 'systemd-libs' 'util-linux-libs'
  'v4l-utils' 'wayland' 'x264' 'zlib'
)
makedepends=(
  'asio' 'cmake' 'extra-cmake-modules' 'ffnvcodec-headers' 'git'
  'nlohmann-json' 'sndio' 'swig' 'uthash' 'websocketpp'
)
optdepends=(
  'libva-intel-driver: hardware encoding for older Intel GPUs'
  'intel-media-driver: hardware encoding for recent Intel GPUs'
  'libva-mesa-driver: hardware encoding'
  'sndio: Sndio input client'
  'v4l2loopback-dkms: virtual camera support'
  'xdg-desktop-portal-impl: Wayland window/screen capture'
)
provides=("$_pkgname=$pkgver" "obs-studio-plugin-browser=$pkgver")
conflicts=("$_pkgname" 'obs-studio-plugin-browser')
options=('!lto')

# Set _plugin_aja=true before running makepkg to enable AJA support.
case ${_plugin_aja:-false} in
  true)
    depends+=('libajantv2')
    _aja=ON
    ;;
  *) _aja=OFF ;;
esac

source=(
  "$_pkgname::git+$url.git#branch=master"
  "$_pkgname-libdshowcapture::git+https://github.com/obsproject/libdshowcapture.git"
  "$_pkgname-obs-browser::git+https://github.com/obsproject/obs-browser.git"
  "$_pkgname-obs-websocket::git+https://github.com/obsproject/obs-websocket.git"
  "$_pkgname-capture-device-support::git+https://github.com/elgatosf/capture-device-support.git"
)
sha256sums=('SKIP' 'SKIP' 'SKIP' 'SKIP' 'SKIP')

pkgver() {
  local _description
  _description=$(git -C "$srcdir/$_pkgname" describe --long --tags \
    --match '[0-9]*' --exclude '*-*' --abbrev=7) || return
  printf '%s\n' "$_description" | sed -E 's/-([0-9]+)-g([0-9a-f]+)$/.r\1.g\2/'
}

prepare() {
  cd "$srcdir/$_pkgname"

  git submodule init
  git config submodule.plugins/obs-browser.url "$srcdir/$_pkgname-obs-browser"
  git config submodule.plugins/obs-websocket.url "$srcdir/$_pkgname-obs-websocket"
  git config submodule.plugins/win-dshow/libdshowcapture.url "$srcdir/$_pkgname-libdshowcapture"
  git -c protocol.file.allow=always submodule update --init

  # libdshowcapture has its own submodule. Use the makepkg source cache here too.
  git -C deps/libdshowcapture/src config submodule.external/capture-device-support.url \
    "$srcdir/$_pkgname-capture-device-support"
  git -C deps/libdshowcapture/src -c protocol.file.allow=always submodule update --init

  # Use Arch's FindCEF.cmake and load the system CEF for both browser targets.
  rm -f cmake/finders/FindCEF.cmake
  sed -Ei 's|(INSTALL_RPATH )"[^"]*"|\1"/usr/lib/cef/"|' \
    plugins/obs-browser/cmake/os-linux.cmake
}

build() {
  local _cef_header=/usr/include/cef/include/cef_api_versions.h
  local _cef_api_version
  _cef_api_version=$(sed -nE \
    's/^#define[[:space:]]+CEF_API_VERSION_LAST[[:space:]]+CEF_API_VERSION_([0-9]+)[[:space:]]*$/\1/p' \
    "$_cef_header") || return
  if [[ ! $_cef_api_version =~ ^[0-9]+$ ]]; then
    printf 'Could not determine CEF_API_VERSION from %s\n' "$_cef_header" >&2
    return 1
  fi

  local _cmake_options=(
    -S "$srcdir/$_pkgname"
    -B "$srcdir/build"
    -DCMAKE_BUILD_TYPE=None
    -DCMAKE_INSTALL_PREFIX=/usr
    -DCMAKE_INSTALL_LIBDIR=lib
    -DCMAKE_COMPILE_WARNING_AS_ERROR=OFF
    -DMbedTLS_DIR=/usr/lib/mbedtls3/cmake/MbedTLS
    -DCEF_API_VERSION="$_cef_api_version"
    -DOBS_VERSION_OVERRIDE="${pkgver%%.r*}"
    -DENABLE_AJA="$_aja"
    -DENABLE_BROWSER=ON
    -DENABLE_JACK=ON
    -DENABLE_LIBFDK=ON
    -DENABLE_NEW_MPEGTS_OUTPUT=OFF
    -DENABLE_VLC=OFF
    -DENABLE_VST=ON
    -DENABLE_VST3=OFF
    -DENABLE_WAYLAND=ON
    -DENABLE_WEBRTC=ON
    -DENABLE_WEBSOCKET=ON
  )

  cmake "${_cmake_options[@]}"
  cmake --build "$srcdir/build"
}

package() {
  DESTDIR="$pkgdir" cmake --install "$srcdir/build"
}
