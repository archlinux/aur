# Maintainer: craftingDragon7 <info@craftingdragon.ch>
# Contributor: KVT ICT <hephaestus@noreply.kvt.nl> (maintainer of kvt version)

pkgname=rusty-teams-git
_pkgname=rusty-teams
pkgver=0.13.0.r107.gb0d6f3b
pkgrel=1
pkgdesc='A fast, native Microsoft Teams client written in Rust (git version)'
arch=('x86_64')
url='https://github.com/danieldaeschle/rusty-teams'
license=('MIT')
depends=(
  'alsa-lib'
  'glib2'
  'glibc'
  'hicolor-icon-theme'
  'libcrypto-awslc'
  'libgcc'
  'libglvnd'
  'libpulse'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'sqlite'
  'vulkan-icd-loader'
  'wayland'
)
makedepends=(
  'cargo'
  'clang'
  'fontconfig'
  'freetype2'
  'git'
  'libpipewire'
  'libva'
  'mold'
  'pkgconf'
)
optdepends=(
  'libpipewire: PipeWire cameras and Wayland screen sharing in calls'
  'libva: VA-API hardware-accelerated video encoding in calls'
  'libxcomposite: X11 screen capture in calls'
  'libxdamage: X11 screen capture in calls'
  'libxext: X11 screen capture in calls'
  'libxfixes: X11 screen capture in calls'
  'libxrandr: X11 screen capture in calls'
  'mpv: in-app chat video playback'
  'onnxruntime: higher-quality camera background segmentation (MODNet)'
  'xdg-desktop-portal: Wayland screen sharing and desktop integration'
)
provides=('rusty-teams')
conflicts=('rusty-teams' 'teams')
options=('!lto')
source=("$_pkgname::git+https://github.com/danieldaeschle/rusty-teams.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 --exclude '*-*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_pkgname"
  local webrtc_tag
  webrtc_tag="$(sed -nE 's/^pub const WEBRTC_TAG: &str = "([^"]+)";/\1/p' vendor/webrtc-sys-build/src/lib.rs)"
  if [[ -z "$webrtc_tag" ]]; then
    echo "error: could not parse WEBRTC_TAG from vendor/webrtc-sys-build/src/lib.rs" >&2
    return 1
  fi
  if [[ "$(cat "$srcdir/webrtc/.tag" 2>/dev/null || true)" != "$webrtc_tag" ]]; then
    rm -rf "$srcdir/webrtc"
    mkdir -p "$srcdir/webrtc"
    curl -fsSL "https://github.com/livekit/rust-sdks/releases/download/${webrtc_tag}/webrtc-linux-x64-release.zip" \
      -o "$srcdir/webrtc/webrtc.zip"
    bsdtar -xf "$srcdir/webrtc/webrtc.zip" -C "$srcdir/webrtc"
    rm -f "$srcdir/webrtc/webrtc.zip"
    # Normalize permissions on the extracted libwebrtc archive (mirrors webrtc-sys-build).
    find "$srcdir/webrtc/linux-x64-release" ! -type l -exec chmod u+rwX {} +
    printf '%s\n' "$webrtc_tag" > "$srcdir/webrtc/.tag"
  fi
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # .cargo/config.toml links with clang and mold; webrtc-sys requires clang 21 or newer.
  export CC=clang CXX=clang++
  # Preserve .cargo/config.toml's mold linker arg when makepkg exports RUSTFLAGS (e.g. DEBUG_RUSTFLAGS).
  export RUSTFLAGS="${RUSTFLAGS:+$RUSTFLAGS }-C link-arg=-fuse-ld=mold"
  # Prevent Cargo from auto-stripping DWARF debuginfo on release builds; makepkg handles stripping/debug splitting.
  export CARGO_PROFILE_RELEASE_STRIP=none
  # Devendor libraries provided by Arch Linux.
  export AWS_LC_SYS_USE_SYSTEM=1
  export AWS_LC_SYS_STATIC=0
  export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
  # Use the prebuilt libwebrtc fetched in prepare() so build() stays offline.
  export LK_CUSTOM_WEBRTC="$srcdir/webrtc/linux-x64-release"
  cargo build -p app --release --frozen
}

package() {
  cd "$_pkgname"
  local component=io.github.danieldaeschle.RustyTeams
  install -Dm755 target/release/teams "$pkgdir/usr/bin/teams"
  install -Dm644 "packaging/linux/$_pkgname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
  for size in 16x16 24x24 32x32 48x48 64x64 128x128 256x256; do
    install -Dm644 "packaging/linux/hicolor/$size/apps/$_pkgname.png" \
      "$pkgdir/usr/share/icons/hicolor/$size/apps/$_pkgname.png"
  done
  sed -e "s/@VERSION@/$pkgver/g" -e "s/@DATE@/$(git log -1 --format=%cs)/g" \
    "packaging/linux/$_pkgname.metainfo.xml.in" > "$srcdir/$component.metainfo.xml"
  install -Dm644 "$srcdir/$component.metainfo.xml" "$pkgdir/usr/share/metainfo/$component.metainfo.xml"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 crates/app/assets/fluent-emoji/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-fluent-emoji"
  install -Dm644 crates/app/assets/emoji/LICENSE-emojibase "$pkgdir/usr/share/licenses/$pkgname/LICENSE-emojibase"
}
