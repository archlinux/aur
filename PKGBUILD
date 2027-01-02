# gravecord for Arch Linux, built from the main branch with gpui's Wayland and X11
# back ends, screen sharing through the ScreenCast portal and keybinds through the
# GlobalShortcuts portal.
#
# Bump _zedcommit with the Zed commit pinned in upstream's README. Rebuilds are
# incremental: keep makepkg's $srcdir between runs (no --cleanbuild).
# The app is one very large crate, so the source build uses incremental release
# compilation, which sccache cannot cache, so sccache is bypassed.
pkgname=gravecord-git
pkgver=0.8.0.r3579.g0bfe899
pkgrel=1
pkgdesc='Unofficial native Discord client written in Rust on GPUI (git source build)'
arch=('x86_64')
url='https://github.com/LoreanXavier/gravecord'
license=('GPL-3.0-or-later')
depends=(
  'alsa-lib'
  'dbus'
  'fontconfig'
  'freetype2'
  'gcc-libs'
  'glib2'
  'glibc'
  'gst-libav'
  'gst-plugin-pipewire'
  'gst-plugin-va'
  'gst-plugins-base'
  'gst-plugins-base-libs'
  'gstreamer'
  'hicolor-icon-theme'
  'libpulse'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'speech-dispatcher'
  'ttf-font'
  'vulkan-driver'
  'vulkan-icd-loader'
  'wayland'
  'xdg-desktop-portal'
  'zlib'
)
optdepends=(
  'gst-plugins-bad: hardware H.264 encoding on NVIDIA graphics (NVENC), or through Vulkan Video'
  'hunspell-en_us: spell checking in English (or another hunspell dictionary)'
)
provides=(gravecord)
conflicts=(gravecord gravecord-bin gravecord-nightly-bin)
options=('!lto' '!debug')
_branch=main
_zedcommit=b5cd310b3b54dfc659fcc06453e6358843dfe216
_toolchain=1.98.1
_threads=

makedepends=('git' 'rustup' 'clang' 'cmake' 'nasm' 'pkgconf' 'vulkan-headers' 'libx11')
source=(
  "$pkgname::git+$url.git#branch=$_branch"
  "zed-$_zedcommit.tar.gz::https://codeload.github.com/zed-industries/zed/tar.gz/$_zedcommit"
)
sha256sums=('SKIP'
            '95ba8be49302b5b4de8df0ae54350056c13fc90a23f2fe104cd54837a0977186')
# Extracted by prepare() only when the pinned checkout changes, so the Zed crates keep their build.
noextract=("zed-$_zedcommit.tar.gz")

pkgver() {
  cd "$pkgname"
  local version
  version=$(sed -n 's/^version = "\(.*\)"/\1/p' app/Cargo.toml | head -1)
  printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$pkgname"
  # The pinned Zed commit with gravecord's patch, set up again only when either changes: a fresh copy would give
  # every Zed crate new timestamps and rebuild them all.
  local stamp
  stamp="$_zedcommit $(sha256sum patches/gpui.patch | cut -d' ' -f1)"
  if [[ "$(cat vendor/zed/.gravecord-prepared 2>/dev/null)" != "$stamp" ]]; then
    rm -rf vendor/zed "$srcdir/zed-$_zedcommit"
    mkdir -p vendor
    bsdtar -xf "$srcdir/zed-$_zedcommit.tar.gz" -C "$srcdir"
    mv "$srcdir/zed-$_zedcommit" vendor/zed
    patch -d vendor/zed -Np1 -i "$srcdir/$pkgname/patches/gpui.patch"
    printf '%s\n' "$stamp" > vendor/zed/.gravecord-prepared
  fi

  export RUSTUP_TOOLCHAIN=$_toolchain
  # Installed once, not updated here: a new compiler throws away the incremental build.
  rustup run "$_toolchain" rustc -V >/dev/null 2>&1 \
    || rustup toolchain install --profile minimal "$_toolchain"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

# Shared by build() and check(); cargo settings are overridable from the environment.
_srcenv() {
  # rust-toolchain.toml names the Windows MSVC toolchain; use the same release for Linux.
  export RUSTUP_TOOLCHAIN=$_toolchain
  : "${CARGO_TARGET_DIR:=$srcdir/target}"
  : "${CARGO_INCREMENTAL:=1}"
  export CARGO_TARGET_DIR CARGO_INCREMENTAL
  export CARGO_PROFILE_RELEASE_INCREMENTAL=true
  # sccache refuses incremental compilations.
  export RUSTC_WRAPPER=
  # makepkg's RUSTFLAGS replace any in cargo's config: name a fast linker again when one is installed.
  if command -v wild >/dev/null; then
    export RUSTFLAGS="${RUSTFLAGS:-} -Clink-arg=-fuse-ld=wild"
  elif command -v mold >/dev/null; then
    export RUSTFLAGS="${RUSTFLAGS:-} -Clink-arg=-fuse-ld=mold"
  fi
  # Keep build paths out of debug info and panic messages.
  export RUSTFLAGS+=" --remap-path-prefix $PWD=/"
  if [[ -n $_threads ]]; then
    export RUSTFLAGS+=" -Zthreads=$_threads"
  fi
}

build() {
  cd "$pkgname"
  _srcenv
  export GRAVECORD_BUILD_COMMIT=$(git rev-parse HEAD)
  export GRAVECORD_BUILD_DIRTY=0
  unset GRAVECORD_CHANNEL GRAVECORD_BUILD_VERSION
  # Release's thin local LTO runs again over the whole app crate on any change (over two minutes of a rebuild), so
  # it is off; the crates that process media in real time are each built as one unit instead, which inlines as
  # well.
  export CARGO_PROFILE_RELEASE_LTO=off
  local unit realtime=()
  for unit in dc-media dc-voice dc-clips; do
    realtime+=(--config "profile.release.package.$unit.codegen-units=1")
  done
  # makepkg sets SOURCE_DATE_EPOCH to the time of each run; build scripts that watch it would rebuild every crate
  # above them each time. The package's own timestamps still use it.
  env -u SOURCE_DATE_EPOCH cargo build --frozen --release -p gravecord "${realtime[@]}"
}

check() {
  # Upstream's tests need a Wayland/Vulkan session and a live Discord connection, so they are not run in a chroot.
  return 0
}

package() {
  local binary="$srcdir/target/release/gravecord"
  local root="$srcdir/$pkgname"
  local branding="$root/app/assets/branding/gravecord/app"
  local lib="$pkgdir/usr/lib/$pkgname"
  # The app looks for app/assets beside its (symlink-resolved) executable.
  install -Dm755 "$binary" "$lib/gravecord"
  install -dm755 "$lib/app"
  cp -r --no-preserve=ownership "$root/app/assets" "$lib/app/assets"
  find "$lib/app/assets" -type d -exec chmod 755 {} +
  find "$lib/app/assets" -type f -exec chmod 644 {} +
  # Its autostart entry names the icon beside the executable.
  install -Dm644 "$branding/gravecord_256.png" "$lib/gravecord.png"

  install -dm755 "$pkgdir/usr/bin"
  ln -s "/usr/lib/$pkgname/gravecord" "$pkgdir/usr/bin/gravecord"

  install -Dm644 "$root/packaging/linux/gravecord.desktop" "$pkgdir/usr/share/applications/gravecord.desktop"
  local size
  for size in 16 20 24 32 40 48 64 256; do
    install -Dm644 "$branding/gravecord_$size.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/gravecord.png"
  done
  install -Dm644 "$branding/gravecord.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/gravecord.svg"
  install -Dm644 "$root/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
