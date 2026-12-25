# Maintainer: Adhitya Thirumala <me at adhithirumala dot com>
# The release workflow fills in pkgver and the source archive's hash.
# Dependencies and build steps match ../arch-git/PKGBUILD: change them together.

pkgname=ferrune
pkgver=0.3.0
pkgrel=1
pkgdesc="Native Matrix chat client built with Rune"
arch=('x86_64')
url="https://github.com/adhi-thirumala/ferrune"
license=('AGPL-3.0-or-later')
depends=(
  glib2
  libxkbcommon
  wayland
  libxcb
  libx11
  libxcomposite
  libxdamage
  libxext
  libxfixes
  libxrandr
  vulkan-icd-loader
  libglvnd
  libdrm
  mesa
  libva
  fontconfig
  icu
  alsa-lib
  libpulse
  opus
  pipewire
  gstreamer
  gst-plugins-base
)
optdepends=(
  'xdg-desktop-portal: screen sharing on Wayland'
  'gst-plugins-good: audio, voice message and video playback'
  'gst-libav: H.264 and AAC playback'
  'gst-plugins-bad: more video formats'
  'geoclue: sharing your own location'
  'hunspell: spell check dictionaries'
)
makedepends=(
  rust
  clang
  cmake
  nasm
  pkgconf
  linux-headers
  git
)
# makepkg's -flto makes clang emit LLVM bitcode for C dependencies, which not every linker reads.
options=(!lto !debug)
source=(
  "ferrune-${pkgver}.tar.gz::https://github.com/adhi-thirumala/ferrune/archive/refs/tags/v${pkgver}.tar.gz"
  "webrtc-linux-x64-release.zip::https://github.com/livekit/rust-sdks/releases/download/webrtc-a6e4448/webrtc-linux-x64-release.zip"
)
sha256sums=(
  '63faae119aa8823042281f41408db99325b27796505ef3f80b35a403ecdbdea8'
  'f132b5744dc5b3d0a4a5cf5e06b8331a0a71fc955e73901cacb9f0ca027031fa'
)

build() {
  cd "${srcdir}/ferrune-${pkgver}"
  # Ignore the flake dev shell, whose cc wrapper forces the wild linker.
  export PATH=/usr/bin
  unset PKG_CONFIG_PATH BINDGEN_EXTRA_CLANG_ARGS CMAKE_INCLUDE_PATH CMAKE_LIBRARY_PATH
  export CC=clang
  export CXX=clang++
  export LIBCLANG_PATH=/usr/lib
  export LK_CUSTOM_WEBRTC="${srcdir}/linux-x64-release"
  # Fat LTO exceeds the memory available to the CI container.
  export CARGO_PROFILE_RELEASE_LTO=thin
  export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
  cargo build --release --locked -p ferrune --bin ferrune
}

package() {
  cd "${srcdir}/ferrune-${pkgver}"
  install -Dm755 target/release/ferrune "${pkgdir}/usr/bin/ferrune"
  install -Dm644 packaging/linux/im.ferrune.Ferrune.desktop \
    "${pkgdir}/usr/share/applications/im.ferrune.Ferrune.desktop"
  install -Dm644 packaging/linux/im.ferrune.Ferrune.metainfo.xml \
    "${pkgdir}/usr/share/metainfo/im.ferrune.Ferrune.metainfo.xml"
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "assets/app-icon/ferrune-${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/im.ferrune.Ferrune.png"
  done
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/ferrune/LICENSE"
}
