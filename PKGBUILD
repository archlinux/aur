# Maintainer: Caleb Maclennan <caleb@alerque.com>

# Last release before fork point, useful for plugins that pin dependencies
_obs_ver=32.2.2

_obs_studio=obs-studio
pkgbase=obs-rust-git
_pkgbase=obs-rust
pkgname=("$_obs_studio-rust-git" "$_obs_studio-rust-plugin-browser-git")
pkgver=1.1.2.r168.g11d73d8
pkgrel=1
pkgdesc="Free, open source software for live streaming and recording"
arch=('x86_64')
url="https://github.com/$_pkgbase"
license=('GPL-2.0-only')
depends=('ffmpeg' 'jansson' 'libxinerama' 'libxkbcommon-x11' 'mbedtls3' 'rnnoise' 'pciutils'
         'qt6-svg' 'curl' 'jack' 'gtk-update-icon-cache' 'pipewire' 'libxcomposite'
         'libdatachannel' 'uthash' 'simde' 'qrcodegencpp-cmake' 'python' 'luajit')
makedepends=('cef' 'cmake' 'libfdk-aac' 'x264' 'swig' 'sndio' 'nlohmann-json'
             'ffnvcodec-headers' 'websocketpp' 'asio' 'extra-cmake-modules'
             'git' 'rust')
source=(
  "$_pkgbase::git+$url/$_obs_studio.git"
  "$_pkgbase-libdshowcapture::git+$url/libdshowcapture.git"
  "$_pkgbase-obs-browser::git+$url/obs-browser.git"
  "$_pkgbase-obs-websocket::git+$url/obs-websocket.git"
)
sha256sums=('SKIP'
            'SKIP'
            'SKIP'
            'SKIP')

_srcenv() {
	export CARGO_HOME="$srcdir"
	if check_option debug y; then
		export CARGO_PROFILE_RELEASE_DEBUG=2
		export CARGO_PROFILE_RELEASE_STRIP=false
	fi
	if check_option lto y; then
		export CARGO_PROFILE_RELEASE_LTO=thin
		export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
	fi
	export CARGO_PROFILE_RELEASE_OPT_LEVEL=3
	export CARGO_TARGET_DIR=target
	export RUSTUP_TOOLCHAIN=stable
}

prepare() {
  cd "$_pkgbase"

  git submodule init

  git config submodule."plugins/obs-browser".url "${srcdir}/${_pkgbase}"-obs-browser
  git config submodule."plugins/obs-websocket".url "${srcdir}/${_pkgbase}"-obs-websocket
  git config submodule."plugins/win-dshow/libdshowcapture".url "${srcdir}/${_pkgbase}"-libdshowcapture

  git -c protocol.file.allow=always submodule update --init --recursive

  # use FindCEF provided by system CEF
  rm cmake/finders/FindCEF.cmake

  # set rpath to /usr/lib/cef for obs-browser plugin
  sed -e 's|INSTALL_RPATH ".*"|INSTALL_RPATH "/usr/lib/cef/"|' -i plugins/obs-browser/cmake/os-linux.cmake

  _srcenv
  cargo fetch --locked --target host-tuple
}

pkgver() {
  cd "$_pkgbase"
  git describe --long --abbrev=7 --tags --match="$_obs_studio-rust-v*" --exclude '*-beta.*' |
    sed 's/^.*-v//;s/-\(alpha\|beta\|rc\)/\1/;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  local _cef_api_version=$(grep -oP 'CEF_API_VERSION_LAST CEF_API_VERSION\_\K[0-9]+' /usr/include/cef/include/cef_api_versions.h)
  echo Setting CEF_API_VERSION to $_cef_api_version

  _srcenv

  local cmake_options=(
    -B build
    -S $_pkgbase
    -DCMAKE_INSTALL_PREFIX="/usr"
    -DCMAKE_COMPILE_WARNING_AS_ERROR=OFF
    -DOBS_BRAND_RUST=ON
    -DOBS_RUST_VERSION="$(sed 's/beta/-beta/' <<< ${pkgver%.r*})"
    -DENABLE_RUST_LIBOBS=ON
    -DMbedTLS_DIR="/usr/lib/mbedtls3/cmake/MbedTLS"
    -DENABLE_BROWSER=ON
    -DCEF_API_VERSION=$_cef_api_version
    -DENABLE_VST=ON
    -DENABLE_VST3=ON
    -DENABLE_VLC=OFF
    -DENABLE_NEW_MPEGTS_OUTPUT=OFF
    -DENABLE_AJA=OFF
    -DENABLE_JACK=ON
    -DENABLE_LIBFDK=ON
    -DENABLE_WEBRTC=ON
    -DCALM_DEPRECATION=ON
    -DENABLE_WEBSOCKET=ON
    -Wno-dev
  )
  cmake "${cmake_options[@]}"
  cmake --build build
}

package_obs-studio-rust-git() {
  provides=("$_obs_studio-rust=${pkgver%%.g*}" "obs-studio=$_obs_ver")
  conflicts=("$_obs_studio-rust")
  optdepends=('libfdk-aac: FDK AAC codec support'
              'libva-intel-driver: hardware encoding for older Intel GPUs'
              'intel-media-driver: hardware encoding for recent Intel GPUs'
              'libva-mesa-driver: hardware encoding'
              'sndio: Sndio input client'
              'v4l2loopback-dkms: virtual camera support'
              'xdg-desktop-portal-impl: Wayland window/screen capture'
              "$_obs_studio-plugin-browser: CEF-based browser plugin"
              )
  DESTDIR="$pkgdir" cmake --install build
}

package_obs-studio-rust-plugin-browser-git() {
  provides=("$_obs_studio-rust-plugin-browser=$pkgver" "obs-studio-plugin-browser=$_obs_ver")
  conflicts=("$_obs_studio-plugin-browser")
  pkgdesc="CEF-based OBS Studio browser plugin"
  url="https://obsproject.com/kb/browser-source"
  depends=('cef' 'glibc' 'libgcc' 'libstdc++' 'libx11' "$_obs_studio-rust" 'qt6-base')

  cd build/plugins
  install -Dm755 obs-browser/obs-browser-page obs-browser/obs-browser.so -t $pkgdir/usr/lib/obs-plugins/
  install -d $pkgdir/usr/share/obs/obs-plugins/
  cp -a obs-browser $pkgdir/usr/share/obs/obs-plugins/
}
