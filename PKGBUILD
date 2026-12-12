# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=yapfast
pkgver=0.5.1
pkgrel=1
_id=io.github.yapfast.Yapfast
# The native library nix/native.nix pins for this release: LiveKit's libwebrtc (x86_64 archive).
# prepare() refuses to build when the release pins a different one, so the binary cannot claim to
# be a release built against another voice stack.
_webrtc=webrtc-51ef663
pkgdesc='Native Discord client that stays light on memory'
arch=(x86_64)
url='https://yapfast.com'
license=(GPL-3.0-or-later OFL-1.1 CC-BY-4.0 ISC MIT Apache-2.0)
# The built-in fonts, icons, themes and Twemoji artwork are in the binary; their upstream notices
# are installed under /usr/share/licenses/yapfast. fontconfig's fc-match supplies fonts for scripts
# the built-in faces lack. DT_NEEDED carries glibc, glib2, libgcc, libpulse, libstdc++ and the
# Wayland and X11 client libraries; ALSA and the rest are loaded at runtime, which is why namcap
# calls them unneeded. The GPU renderer uses Vulkan, falling back to OpenGL where Vulkan is absent.
depends=(
  alsa-lib fontconfig glib2 glibc hicolor-icon-theme libgcc libpulse libstdc++
  libx11 libxcb libxcursor libxi libxkbcommon libxkbcommon-x11 wayland
)
optdepends=(
  'vulkan-icd-loader: drawing with the GPU (Settings, Render with the GPU)'
  'libglvnd: drawing with the GPU through OpenGL, where there is no Vulkan'
  'pipewire: screen sharing through the desktop portal'
  'libdrm: screen sharing through the desktop portal'
  'mesa: screen sharing through the desktop portal (libgbm)'
  'libva: encoding streams on AMD and Intel GPUs (VA-API)'
  'intel-media-driver: encoding streams on Intel GPUs'
  'libxcomposite: screen sharing on X11'
  'libxdamage: screen sharing on X11'
  'libxext: screen sharing on X11'
  'libxfixes: screen sharing on X11'
  'libxrandr: screen sharing on X11'
)
makedepends=(rust clang cmake llvm21 nasm pkgconf protobuf)
# webrtc-sys compiles C++ with clang while rustc links with its own LLVM; LTO objects are not
# interchangeable between them.
options=(!lto)
source=(
  "$pkgname-$pkgver.tar.gz::https://github.com/yapfast/yapfast/archive/refs/tags/v$pkgver.tar.gz"
  "$_webrtc-linux-x64-release.zip::https://github.com/livekit/rust-sdks/releases/download/$_webrtc/webrtc-linux-x64-release.zip"
)
sha256sums=('8adbe8c33bf7f7155824c224beb9d3ca3c4b388bf203d202f2e875e092a35a28'
            'dce9d9414cd8e2cc9a471c054481851b257ad2a879112ce5be56369b4fefdaed')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  # The native pin belongs to one release: a stale libwebrtc builds a binary whose version does not
  # describe the voice stack it links. Name the release's own value in the error.
  local _pin
  _pin=$(sed -nE 's|.*/rust-sdks/releases/download/([^/]+)/webrtc-linux-.*|\1|p' nix/native.nix)
  [[ $_pin == "$_webrtc" ]] || {
    echo "nix/native.nix pins libwebrtc $_pin, but _webrtc is $_webrtc. Set _webrtc=$_pin." >&2
    return 1
  }
  # Cargo.lock's crates.io and git dependencies cannot be declared in source=(); fetch them here so
  # the build itself runs offline.
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CC=clang CXX=clang++ PROTOC=/usr/bin/protoc
  # Without it build_info.rs reports a development build, whatever CARGO_PKG_VERSION says.
  export YAPFAST_RELEASE=1
  # The prebuilt native library the build links against, instead of the network one its build
  # script would fetch.
  export LK_CUSTOM_WEBRTC="$srcdir/linux-x64-release"
  # Rust's panic locations and C/C++'s __FILE__ would otherwise name the builder's directories.
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src/debug/$pkgname"
  export CFLAGS="${CFLAGS:-} -ffile-prefix-map=$srcdir=/usr/src/debug/$pkgname"
  export CXXFLAGS="${CXXFLAGS:-} -ffile-prefix-map=$srcdir=/usr/src/debug/$pkgname"
  # With makepkg's debug option, yapfast-debug gets full debug info for yapfast's own crates and line
  # tables for the dependencies, which shrinks the binary makepkg has to split and strip. makepkg's
  # -C debuginfo=2 would apply to every crate, so it is taken out of RUSTFLAGS; the release profile
  # strips at link time (Cargo.toml), so that is turned off too.
  local _debug=()
  if check_option debug y; then
    RUSTFLAGS=$(sed -E 's/(^| )-C ?debuginfo=[^ ]*//g' <<<"$RUSTFLAGS")
    export CARGO_PROFILE_RELEASE_DEBUG=line-tables-only CARGO_PROFILE_RELEASE_STRIP=false
    local _crate
    for _crate in yapfast yapfast-core yapfast-discord yapfast-iced yapfast-iced-kit; do
      _debug+=(--config "profile.release.package.$_crate.debug=\"full\"")
    done
  fi
  # The Discord-only feature set the releases ship.
  cargo build --frozen "${_debug[@]}" --release --no-default-features --features desktop,discord
  # yapfast-debug copies the crates' sources with their modes, and some crates ship files readable
  # by their owner only.
  chmod -R a+rX "${CARGO_HOME:-$HOME/.cargo}/registry/src"
}

# No check(): upstream's tests need a display and its fake Discord server (nix/package.nix).

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/yapfast "$pkgdir/usr/bin/yapfast"
  install -Dm644 assets/icons/app/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_id.svg"
  install -Dm644 "packaging/linux/$_id.desktop" "$pkgdir/usr/share/applications/$_id.desktop"
  install -Dm644 "packaging/linux/$_id.metainfo.xml" "$pkgdir/usr/share/metainfo/$_id.metainfo.xml"
  # The fonts, icons, themes and Twemoji artwork are embedded in the binary; ship the notices that
  # came with them, including the attributions their licences require.
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  local _licence
  for _licence in assets/licenses/fonts/*/LICENSE* assets/licenses/icons/LICENSE \
                  assets/licenses/LICENSE-*.txt assets/licenses/twemoji/LICENSE-GRAPHICS \
                  docs/third-party/fonts.md docs/third-party/icons.md docs/third-party/twemoji.md; do
    install -Dm644 "$_licence" "$pkgdir/usr/share/licenses/$pkgname/${_licence#assets/licenses/}"
  done
}

latestver() {
  gh api --paginate repos/yapfast/yapfast/tags --jq '.[].name' |
    sed -nE 's/^v([0-9]+(\.[0-9]+)*)$/\1/p' | sort -V | tail -1
}
