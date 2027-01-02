# Maintainer: Ismet Togay <ismet.togay at gmail dot com>
# Contributor: Gianluca Mazza <info at gianlucamazza dot it>

pkgname=cline-desktop
pkgver=0.0.52
pkgrel=1
# Keep in sync with engines.bun in upstream's package.json: the build aborts on any
# other version, and this runtime is embedded in the CLI that the app ships.
_bunver=1.4.2
pkgdesc="AI coding agent that reads code, edits files and runs commands"
arch=('x86_64')
url="https://cline.bot/desktop"
license=('Apache-2.0')
# libayatana-appindicator is dlopen()ed for the tray icon; the app panics without it
depends=(
  'cairo'
  'dbus'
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
)
optdepends=(
  'git: repository status, diffs and worktrees'
  'github-cli: pull request status'
  'openssh: run tasks on remote hosts'
  'ripgrep: faster file indexing and code search'
)
# !strip: strip discards the JavaScript payload Bun appends to its executables
# !lto: the ring crate fails to link when its C code is built with GCC LTO
options=('!strip' '!debug' '!lto')
_bunurl="https://github.com/oven-sh/bun/releases/download/bun-v$_bunver"
source=(
  "$pkgname-$pkgver.tar.gz::https://github.com/cline/cline/archive/refs/tags/desktop-v$pkgver.tar.gz"
  "bun-$_bunver-linux-x64-baseline.zip::$_bunurl/bun-linux-x64-baseline.zip"
  "bun-$_bunver-linux-aarch64.zip::$_bunurl/bun-linux-aarch64.zip"
  "$pkgname.desktop"
)
sha256sums=('71ec62483f0f68332470dfb2d4415a076e0275e40df2b96159f00279845baa89'
            'c678040f14fe0440eb839d37cbd0ce4c051a32da72806ac97de6a6aab6bf728f'
            '54328bbc2d9c8e0c9f892c544d66c57a83b84139e34909e5ee81758f1ac8fda7'
            '2398c88c29e8abc09548392674cc1f2e899de181cc397f52e7f5d5ea41d36790')

_srcdir="cline-desktop-v$pkgver"
_appdir="apps/examples/desktop-app"
_target="$CARCH-unknown-linux-gnu"

_setenv() {
  export PATH="$srcdir/bun-linux-x64-baseline:$PATH"
  export BUN_INSTALL_CACHE_DIR="$srcdir/bun-cache"
  export CARGO_HOME="$srcdir/cargo-home"
  export RUSTUP_TOOLCHAIN=stable
  export NEXT_TELEMETRY_DISABLED=1
  export DO_NOT_TRACK=1
}

prepare() {
  _setenv
  cd "$_srcdir"

  # Seed the runtimes that "bun build --compile" would otherwise download unverified
  local _arch
  mkdir -p "$BUN_INSTALL_CACHE_DIR"
  for _arch in x64-baseline aarch64; do
    install -m755 "$srcdir/bun-linux-$_arch/bun" \
      "$BUN_INSTALL_CACHE_DIR/bun-linux-$_arch-v$_bunver"
  done

  # Both CPUs: the app bundles an x86_64 and an aarch64 CLI for SSH remotes
  bun install --frozen-lockfile --ignore-scripts --os=linux --cpu=x64 --cpu=arm64

  cargo fetch --locked --target "$_target" --manifest-path "$_appdir/src-tauri/Cargo.toml"
}

build() {
  _setenv
  export CARGO_NET_OFFLINE=true
  export CARGO_PROFILE_RELEASE_STRIP=symbols
  export RUSTFLAGS+=" --remap-path-prefix=$srcdir=/usr/src/$pkgname"
  cd "$_srcdir"

  # The webview imports SDK packages that must exist before Tauri's own build hook runs
  bun run build:sdk

  # No updater endpoints: this is upstream's switch for turning off self-updates
  cd "$_appdir"
  bun run build:binary --no-bundle \
    --config '{"mainBinaryName":"cline-desktop","plugins":{"updater":{"endpoints":[]}}}' \
    -- --frozen
}

check() {
  _setenv
  export CARGO_NET_OFFLINE=true
  export RUSTFLAGS+=" --remap-path-prefix=$srcdir=/usr/src/$pkgname"
  cd "$_srcdir/$_appdir"

  cargo test --frozen --release --manifest-path src-tauri/Cargo.toml

  # Upstream's release smoke test: starts the built CLI and backend against a private hub
  CLINE_TEST_DESKTOP_CLI_BIN="src-tauri/bin/cline-cli-$_target" \
  CLINE_TEST_DESKTOP_BACKEND_BUNDLE="src-tauri/bin/desktop-backend/index.js" \
    bun test scripts/desktop-startup.test.ts
}

package() {
  cd "$_srcdir/$_appdir/src-tauri"

  # Tauri looks for its resources in /usr/lib/<productName>
  local _libdir="$pkgdir/usr/lib/Cline"

  install -Dm755 target/release/cline-desktop -t "$pkgdir/usr/bin/"
  install -Dm644 icons/app/*.png -t "$_libdir/icons/app/"
  install -Dm644 bin/THIRD_PARTY_NOTICES.txt -t "$_libdir/bin/"
  # Not the whole directory: the smoke test in check() leaves a probe file in it
  install -Dm644 bin/desktop-backend/index.js -t "$_libdir/bin/desktop-backend/"
  cp -R --no-preserve=ownership bin/desktop-backend/plugin-runtime "$_libdir/bin/desktop-backend/"
  install -Dm755 bin/remote-helpers/* -t "$_libdir/bin/remote-helpers/"

  # The app runs the cline-cli next to its own binary. It is the same build as the
  # x86_64 remote helper, so link it instead of shipping 160 MB twice.
  cmp "bin/cline-cli-$_target" "bin/remote-helpers/cline-$_target"
  ln -s "../lib/Cline/bin/remote-helpers/cline-$_target" "$pkgdir/usr/bin/cline-cli"

  install -Dm644 "$srcdir/$pkgname.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 linux/metainfo/stable/bot.cline.app.metainfo.xml -t "$pkgdir/usr/share/metainfo/"
  sed -i "s|Cline\.desktop</launchable>|$pkgname.desktop</launchable>|" \
    "$pkgdir/usr/share/metainfo/bot.cline.app.metainfo.xml"

  local _icon _size
  for _icon in 32x32 64x64 128x128 128x128@2x:256x256 icon:512x512; do
    _size="${_icon#*:}"
    install -Dm644 "icons/${_icon%:*}.png" \
      "$pkgdir/usr/share/icons/hicolor/$_size/apps/$pkgname.png"
  done

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  ln -s /usr/lib/Cline/bin/THIRD_PARTY_NOTICES.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
}
