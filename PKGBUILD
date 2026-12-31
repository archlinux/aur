# Maintainer: craftingDragon7 <info@craftingdragon.ch>
# Contributor: KVT ICT <hephaestus@noreply.kvt.nl> (maintainer of kvt version)

pkgname=rusty-teams
pkgver=0.13.0
pkgrel=1
_commit=23fac80a60118bc3a1a20a4c4e4bcd15f1493ad4
_webrtc_tag=webrtc-89d790b
pkgdesc='A fast, native Microsoft Teams client written in Rust'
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
  'libva: VA-API hardware-accelerated video encoding and decoding in calls'
  'libxcomposite: X11 screen capture in calls'
  'libxdamage: X11 screen capture in calls'
  'libxext: X11 screen capture in calls'
  'libxfixes: X11 screen capture in calls'
  'libxrandr: X11 screen capture in calls'
  'mpv: in-app chat video playback'
  'onnxruntime: higher-quality camera background segmentation (MODNet)'
  'xdg-desktop-portal: Wayland screen sharing and desktop integration'
)
conflicts=('teams')
options=('!lto')
source=(
  "$pkgname::git+https://github.com/danieldaeschle/rusty-teams.git#tag=v${pkgver}"
  "webrtc-linux-x64-release-${_webrtc_tag}.zip::https://github.com/livekit/rust-sdks/releases/download/${_webrtc_tag}/webrtc-linux-x64-release.zip"
)
sha256sums=('1ee6237ca6d34ea8bfce99162b97ed4d06324e6a18370a236d5060dc468d4bba'
            'b167adad5291cea0e4d66a0454d9d52d2ad714e6b0ed70f4410317d3ebde70c5')

prepare() {
  # Normalize permissions on the extracted libwebrtc archive (mirrors webrtc-sys-build).
  find "$srcdir/linux-x64-release" ! -type l -exec chmod u+rwX {} +
  cd "$pkgname"
  # Ensure the tag still points at the expected release commit.
  [[ "$(git rev-parse HEAD)" == "$_commit" ]] || {
    echo "tag v$pkgver is not commit $_commit" >&2
    return 1
  }
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname"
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
  # Use the checksum-verified prebuilt libwebrtc from source=() so build() stays offline.
  export LK_CUSTOM_WEBRTC="$srcdir/linux-x64-release"
  # Tagged build: the app displays the release tag as its version.
  export GITHUB_REF_NAME="v$pkgver"
  export GITHUB_REF_TYPE=tag
  cargo build -p app --release --frozen
}

package() {
  cd "$pkgname"
  local component=io.github.danieldaeschle.RustyTeams
  install -Dm755 target/release/teams "$pkgdir/usr/bin/teams"
  install -Dm644 "packaging/linux/$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
  for size in 16x16 24x24 32x32 48x48 64x64 128x128 256x256; do
    install -Dm644 "packaging/linux/hicolor/$size/apps/$pkgname.png" \
      "$pkgdir/usr/share/icons/hicolor/$size/apps/$pkgname.png"
  done
  sed -e "s/@VERSION@/$pkgver/g" -e "s/@DATE@/$(git log -1 --format=%cs)/g" \
    "packaging/linux/$pkgname.metainfo.xml.in" > "$srcdir/$component.metainfo.xml"
  install -Dm644 "$srcdir/$component.metainfo.xml" "$pkgdir/usr/share/metainfo/$component.metainfo.xml"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 crates/app/assets/fluent-emoji/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-fluent-emoji"
  install -Dm644 crates/app/assets/emoji/LICENSE-emojibase "$pkgdir/usr/share/licenses/$pkgname/LICENSE-emojibase"
}
