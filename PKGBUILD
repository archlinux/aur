# Maintainer: M0N7Y5
# shellcheck shell=bash disable=SC2034,SC2154

pkgname=fluxer-oxygen-git
_pkgname=fluxer-oxygen-canary
_appid=com.fluxer.oxygen.canary
_flutterver=3.50.2
pkgver=2026.12.100.r3963.g0de8251
pkgrel=1
pkgdesc='Fluxer Oxygen, the Flutter desktop client for Fluxer (canary branch, built against system WebKit and mpv)'
arch=('x86_64')
url='https://github.com/fluxerapp/flutter_client'
license=(
  'AGPL-3.0-only'
  'LicenseRef-Fluxer-AppStore-Exception'
)
# Run time only: bubblewrap and xdg-dbus-proxy run the web view's sandbox; the
# gst-plugins-* packages play web view media (gst-plugins-bad has opusparse).
# libpulse also ships parecord and pactl, which voice messages spawn; ffmpeg
# encodes their file-capture fallback.
depends=(
  'at-spi2-core'
  'bubblewrap'
  'cairo'
  'ffmpeg'
  'fontconfig'
  'glib2'
  'glibc'
  'gst-plugins-bad'
  'gst-plugins-base'
  'gst-plugins-good'
  'gstreamer'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'libdrm'
  'libepoxy'
  'libgcc'
  'libpulse'
  'libsecret'
  'libsoup3'
  'libstdc++'
  'libx11'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxrandr'
  'mesa'
  'mpv'
  'pango'
  'wayland'
  'wpewebkit'
  'xdg-dbus-proxy'
)
optdepends=(
  'gst-libav: more codecs in the web view'
  'xdg-utils: open links in the default browser'
)
makedepends=(
  'clang'
  'cmake'
  'git'
  'jq'
  'ninja'
  'pkgconf'
  'rustup'
  'unzip'
)
provides=("${_pkgname}")
conflicts=(
  "${_pkgname}"
  "${_pkgname}-bin"
)
source=(
  'flutter_client::git+https://github.com/fluxerapp/flutter_client.git#branch=canary'
  'dart_sdk::git+https://github.com/fluxerapp/dart_sdk.git'
  'fluxer::git+https://github.com/fluxerapp/fluxer.git'
  "https://storage.googleapis.com/flutter_infra_release/releases/stable/linux/flutter_linux_${_flutterver}-stable.tar.xz"
)
sha256sums=('SKIP'
            'SKIP'
            'SKIP'
            '7a625ddf6a3370342e36e9a8b81092150f02455457ba81a17286e1ad0fd71462')

# Flutter, pub, rustup and cargo write under $HOME; keep that inside $srcdir.
_buildenv() {
  export HOME="$srcdir/.home"
  export XDG_CONFIG_HOME="$HOME/.config"
  export PUB_CACHE="$srcdir/.pub-cache"
  export RUSTUP_HOME="$srcdir/.rustup"
  export CARGO_HOME="$srcdir/.cargo"
  export FLUTTER_ROOT="$srcdir/flutter"
  export PATH="$FLUTTER_ROOT/bin:$PUB_CACHE/bin:$CARGO_HOME/bin:$PATH"
  export FLUTTER_SUPPRESS_ANALYTICS=true
  export DART_SUPPRESS_ANALYTICS=true
  mkdir -p "$XDG_CONFIG_HOME"
}

prepare() {
  cd flutter_client || return
  git submodule init
  git config submodule.dart_sdk.url "$srcdir/dart_sdk"
  git config submodule.fluxer.url "$srcdir/fluxer"
  git -c protocol.file.allow=always submodule update

  _buildenv
  flutter config --no-analytics --enable-native-assets
  dart --disable-analytics
}

# canary has no release tags: the pubspec version, then the commit count for ordering.
pkgver() {
  cd flutter_client || return
  local _ver
  _ver=$(sed -n 's/^version: *\([0-9.]*\).*/\1/p' pubspec.yaml)
  printf '%s.r%s.g%s' "$_ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd flutter_client || return
  _buildenv
  rustup toolchain install stable --profile minimal
  rustup default stable
  (cd ../fluxer && rustup toolchain install)

  dart tool/configure_build.dart --profile=oss
  flutter pub get
  bash tool/pub_get_packages.sh
  bash tool/prefetch_native_rust_toolchains.sh
  dart run build_runner build
  flutter build linux --release \
    --dart-define-from-file=tool/dart_defines/canary.json
}

package() {
  local _bundle="$srcdir/flutter_client/build/linux/x64/release/bundle"
  local _dest="$pkgdir/usr/lib/$_pkgname"

  install -d "$_dest"
  cp -a "$_bundle/." "$_dest/"

  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/$_pkgname/fluxer_oxygen" "$pkgdir/usr/bin/$_pkgname"

  # The file name must stay the app id: the app skips writing its own launcher
  # only when it finds this entry, and Wayland matches windows by it.
  sed "s|^Exec=fluxer_oxygen |Exec=/usr/bin/$_pkgname |" "$_bundle/data/$_appid.desktop" |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$_appid.desktop"
  install -Dm644 "$_bundle/data/app_icon.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_appid.png"

  install -Dm644 "$srcdir/flutter_client/LICENSE" "$srcdir/flutter_client/LICENSE-APPSTORE-EXCEPTION" \
    -t "$pkgdir/usr/share/licenses/$pkgname"
}

# vim:set ts=2 sw=2 et:
