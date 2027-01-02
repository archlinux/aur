# Maintainer: Ismet Togay <ismet.togay at gmail dot com>
# Contributor: Insidious Fiddler <aur at codycody31 dot dev>

pkgname=neohtop
pkgver=1.3.0
pkgrel=1
pkgdesc="Desktop system monitor with process tree, GPU, network and port views"
arch=('x86_64')
url="https://abdenasser.github.io/neohtop/"
license=('MIT')
# libayatana-appindicator is dlopen()ed for the tray icon; the app panics without it
depends=(
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'libgcc'
  'libsoup3'
  'webkit2gtk-4.1'
  'xdg-utils'
)
makedepends=(
  'cargo'
  'nodejs'
  'npm'
)
optdepends=('nvidia-utils: NVIDIA GPU monitoring')
# !lto: the ring crate fails to link when its C code is built with GCC LTO
options=('!lto')
source=(
  "$pkgname-$pkgver.tar.gz::https://github.com/Abdenasser/neohtop/archive/refs/tags/v$pkgver.tar.gz"
  "$pkgname.desktop"
)
sha256sums=('b967c22c659f73e309fade15a1c1a0a1404a3a4ea43c929d14cda54e811620ca'
            'cb83ad96a0cae3d2a571a62551ac37b58fa55b7077616b6052d99391ec89ec6b')

_setenv() {
  export npm_config_cache="$srcdir/npm-cache"
  export CARGO_HOME="$srcdir/cargo-home"
  export RUSTUP_TOOLCHAIN=stable
  # Leave stripping to makepkg, which also splits out the debug symbols
  export CARGO_PROFILE_RELEASE_STRIP=false
  export RUSTFLAGS+=" --remap-path-prefix=$srcdir=/usr/src/debug/$pkgname"
  # Telemetry is compiled in only when this is set
  unset NEOHTOP_ANALYTICS_ENDPOINT
}

prepare() {
  _setenv
  cd "$pkgname-$pkgver"

  # Transparent windows stay unpainted on Wayland with WebKitGTK >= 2.54 if compositing is
  # disabled; use shared memory instead: https://github.com/Abdenasser/neohtop/pull/219
  sed -i 's/WEBKIT_DISABLE_DMABUF_RENDERER/WEBKIT_DMABUF_RENDERER_FORCE_SHM/' src-tauri/src/main.rs
  grep -q 'WEBKIT_DMABUF_RENDERER_FORCE_SHM' src-tauri/src/main.rs

  # --ignore-scripts: skips the git hook setup, nothing else needs install scripts
  npm ci --ignore-scripts --no-audit --no-fund
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu" --manifest-path src-tauri/Cargo.toml
}

build() {
  _setenv
  cd "$pkgname-$pkgver"

  npm run tauri -- build --ci --no-bundle \
    --config '{"mainBinaryName":"neohtop"}' -- --frozen
}

check() {
  _setenv
  cd "$pkgname-$pkgver"

  npm run test:release
  cargo test --frozen --manifest-path src-tauri/Cargo.toml
}

package() {
  install -Dm644 "$pkgname.desktop" -t "$pkgdir/usr/share/applications/"

  cd "$pkgname-$pkgver"
  install -Dm755 "src-tauri/target/release/$pkgname" -t "$pkgdir/usr/bin/"

  local _icon
  for _icon in 32x32:32x32 128x128:128x128 128x128@2x:256x256 icon:512x512; do
    install -Dm644 "src-tauri/icons/${_icon%:*}.png" \
      "$pkgdir/usr/share/icons/hicolor/${_icon#*:}/apps/$pkgname.png"
  done

  # licenses/ holds the notices of third-party code copied into the app
  install -Dm644 LICENSE licenses/*.md -t "$pkgdir/usr/share/licenses/$pkgname/"
}
