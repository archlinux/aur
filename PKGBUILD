# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=lightning-matrix
pkgver=0.11.1
pkgrel=1
# Commit of the release tag, shown in the About dialog. Update together with pkgver:
#   git ls-remote https://github.com/lightning-matrix/lightning 'refs/tags/v<pkgver>^{}'
_commit=9ab7fed6684c449b52af823fabaf5c6df447c900
pkgdesc='Native Qt 6 Matrix desktop client using the official Rust Matrix SDK'
arch=('x86_64' 'aarch64')
url='https://github.com/lightning-matrix/lightning'
license=('GPL-3.0-or-later')
depends=(
  'gcc-libs'
  'glib2'
  'glibc'
  'gst-plugin-pipewire'
  'gst-plugins-bad'
  'gst-plugins-bad-libs'
  'gst-plugins-base'
  'gst-plugins-base-libs'
  'gst-plugins-good'
  'gstreamer'
  'hicolor-icon-theme'
  'libnice'
  'libpulse'
  'libsecret'
  'libxcb'
  'openssl'
  'qt6-base'
  'qt6-declarative'
  'qt6-imageformats'
  'qt6-multimedia'
  'qt6-svg'
  'zlib'
)
makedepends=(
  'cargo'
  'cmake'
  'ninja'
  'perl'
  'python'
  'qt6-tools'
)
optdepends=(
  'enchant: spell checking'
  'hunspell: spell checking without enchant'
  'kimageformats: additional image formats such as JPEG XL'
  'noto-fonts-emoji: color emoji'
  'org.freedesktop.secrets: secure credential storage'
  'xdg-desktop-portal: screen sharing on Wayland'
)
# C code bundled in Rust crates must not be compiled to GCC LTO objects.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('7efa8729b2845865fda3c1bc6a5d6951051088540f46f9b7c74203dfeb552414')

prepare() {
  cd "lightning-$pkgver"
  cargo fetch --locked --target "$(rustc --print host-tuple)" --manifest-path rust/Cargo.toml
}

build() {
  # Upstream's release profile uses fat LTO with a single codegen unit, which is very slow.
  # Use the same lighter settings as upstream's Nix package.
  export CARGO_PROFILE_RELEASE_LTO=thin
  export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16

  local cmake_options=(
    -S "lightning-$pkgver"
    -B build
    -G Ninja
    # Anything but Release builds the Rust backend with the debug profile.
    -D CMAKE_BUILD_TYPE=Release
    -D CMAKE_INSTALL_PREFIX=/usr
    -D CMAKE_SKIP_INSTALL_RPATH=ON
    -D BUILD_TESTING=OFF
    -D ENABLE_RUST_SDK_BACKEND=ON
    -D LIGHTNING_RUST_ONLY=ON
    -D LIGHTNING_ENABLE_UPDATER=OFF
    -D LIGHTNING_DISABLE_CCACHE=ON
    -D LIGHTNING_REQUIRE_WEBRTC=ON
    -D LIGHTNING_REQUIRE_QT_SVG=ON
    # Avoid Qt's private ABI, so Qt minor updates do not require a rebuild.
    -D LIGHTNING_PORTABLE_QT_ABI=ON
    # Otherwise these are enabled by whatever happens to be installed at build time.
    -D LIGHTNING_AI_BERGAMOT=OFF
    -D LIGHTNING_AI_LLAMA=OFF
    -D LIGHTNING_AI_TESSERACT=OFF
    -D LIGHTNING_AI_WHISPER=OFF
    # Without this, CMake would record the commit of the surrounding AUR repository.
    -D LIGHTNING_SOURCE_SHA="$_commit"
  )

  cmake "${cmake_options[@]}"
  cmake --build build
}

check() {
  local info
  info="$(build/lightning-matrix --build-info)"
  printf '%s\n' "$info"
  grep -qx 'matrix_backend: rust' <<< "$info"
  grep -qx 'mock_backend_compiled: false' <<< "$info"
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "lightning-$pkgver/packaging-ci/packaging/common/lightning.metainfo.xml" \
    -t "$pkgdir/usr/share/metainfo"
}
