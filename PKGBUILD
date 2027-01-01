# Maintainer: federico.cerruti <cerruti.federico@gmail.com>

pkgname=conflux-teams
_name=conflux
pkgver=0.4.0
pkgrel=1
_webrtc=webrtc-89d790b
pkgdesc='Unofficial Microsoft Teams client for GNOME'
arch=('x86_64')
url='https://github.com/wolfanger/conflux'
# Conflux is MIT; the rest is in the libraries built into the program
license=('MIT AND Apache-2.0 AND BSD-3-Clause AND ISC AND MPL-2.0 AND LGPL-2.1-or-later')
depends=(
  'alsa-lib'
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'graphene'
  'gst-libav'
  'gst-plugins-base'
  'gst-plugins-good'
  'gstreamer'
  'gtk4'
  'hicolor-icon-theme'
  'libadwaita'
  'libgcc'
  'libstdc++'
  'pango'
)
# Hardware video in calls: VA-API (Intel, AMD) is always built in. NVIDIA is built in when cuda is
# installed; it is not in makedepends because it is a 2.6 GB download for one header. The program
# needs only the driver (nvidia-utils), and still runs on computers without an NVIDIA card.
makedepends=(
  'cargo'
  'clang'
  'gettext'
  'libpipewire'
  'libva'
  'mold'
  'python'
)
optdepends=(
  'chromium: sign in (or another Chromium-based browser)'
  'firefox: sign in'
  'gnome-shell-extension-appindicator: tray icon in GNOME'
  'libpipewire: cameras and screen sharing on Wayland'
  'libva: hardware video in calls (Intel, AMD)'
  'nvidia-utils: hardware video in calls (NVIDIA, if cuda was installed for the build)'
  'onnxruntime: faster background effects in calls'
  'xdg-desktop-portal: screen sharing on Wayland'
)
# Other programs that install /usr/bin/conflux: a file synchronizer and a blockchain node
conflicts=('conflux' 'conflux-rust')
# libwebrtc is a prebuilt static library for clang; makepkg's LTO flags are for GCC
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "$_webrtc-linux-x64.zip::https://github.com/livekit/rust-sdks/releases/download/$_webrtc/webrtc-linux-x64-release.zip")
sha256sums=('3c4bfd91d3dbc7a9f042c900324c9ffd51d432f7388c448b74a46ccac552988f'
            'b167adad5291cea0e4d66a0454d9d52d2ad714e6b0ed70f4410317d3ebde70c5')

# The folder of CUDA, if it is installed
_cuda() {
  local dir
  for dir in "${CUDA_HOME:-}" "${CUDA_PATH:-}" /opt/cuda /usr/local/cuda; do
    if [[ -n "$dir" && -f "$dir/include/cuda.h" ]]; then
      echo "$dir"
      return
    fi
  done
}

_env() {
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CARGO_INCREMENTAL=0
  export LK_CUSTOM_WEBRTC="$srcdir/linux-x64-release"
  local cuda="$(_cuda)"
  if [[ -n "$cuda" ]]; then
    # Stop rather than leave the NVIDIA or VA-API support out unnoticed
    export CUDA_HOME="$cuda" LK_REQUIRE_HW_VIDEO=1
  fi
  # aws-lc-sys compiles its jitter entropy source with -O0 and fails if a later -O overrides it;
  # cargo passes the optimization level to the other C and C++ code itself
  local level
  for level in -Ofast -Og '-O[0-9sz]'; do
    CFLAGS="${CFLAGS//$level/}" CXXFLAGS="${CXXFLAGS//$level/}"
  done
  export CFLAGS CXXFLAGS
  # makepkg's RUSTFLAGS replace the ones in .cargo/config.toml, which select mold
  # (once: check() runs in the same shell as build(), and other flags compile everything again)
  if [[ "$RUSTFLAGS" != *-fuse-ld=mold* ]]; then
    export RUSTFLAGS="$RUSTFLAGS -C link-arg=-fuse-ld=mold --remap-path-prefix=$srcdir=/usr/src/debug/$pkgname"
  fi
}

prepare() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_name-$pkgver"
  _env
  if [[ -n "$(_cuda)" ]]; then
    echo "CUDA found in $(_cuda): building with hardware video for NVIDIA cards"
  else
    echo "CUDA not found: building without hardware video for NVIDIA cards (install cuda first to get it)"
  fi
  cargo build --frozen --release -p conflux
}

check() {
  cd "$_name-$pkgver"
  _env
  cargo test --frozen --release -p conflux
}

package() {
  cd "$_name-$pkgver"
  _env
  DESTDIR="$pkgdir" PREFIX=/usr crates/gnome/install.sh --no-build
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  CARGO_NET_OFFLINE=true python packaging/conflux/licenses.py \
    "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES"
}
