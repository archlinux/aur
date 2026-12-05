# Maintainer: Emanuele Sparvoli <sparvoli@gmail.com>
#
# Open4K built with NVIDIA DLSS upscaling and DLSS Frame Generation.
# The DLSS SDK cannot be distributed with GPL code, so this package only
# downloads it from NVIDIA's GitHub and builds on your machine. Don't share
# the built package. Without an NVIDIA RTX card, install open4k instead.
pkgname=open4k-dlss
_pkgname=open4k
pkgver=0.1.0
_dlssver=310.9.16
pkgrel=1
pkgdesc="Viewer and recorder for HDMI capture cards with GPU upscaling, frame generation and Elgato 4K X/4K S controls (with NVIDIA DLSS)"
arch=('x86_64')
url="https://github.com/emaspa/open4k"
license=('GPL-3.0-or-later' 'MIT' 'LicenseRef-NVIDIA-RTX-SDK')
depends=('gstreamer' 'gst-plugins-base' 'gst-plugins-base-libs' 'gst-plugins-good' 'glib2'
         'libusb' 'systemd-libs' 'vulkan-icd-loader' 'libxkbcommon' 'wayland'
         'libx11' 'libxcursor' 'libxi' 'libxrandr' 'hicolor-icon-theme'
         'gcc-libs' 'nvidia-utils')
makedepends=('cargo' 'pkgconf' 'vulkan-headers')
optdepends=('gst-plugins-bad-libs: NVENC encoders'
            'gst-plugin-va: VA-API encoders'
            'gst-plugins-bad: SVT-AV1 and x265 encoders'
            'gst-plugins-ugly: x264 encoder'
            'gst-libav: AAC audio for MP4 recordings'
            'gst-plugin-pipewire: PipeWire audio sources')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
install=open4k-dlss.install
# NVIDIA's libraries are installed as shipped; the open4k binary is
# stripped in package().
options=('!lto' '!strip' '!debug')

# The parts of the SDK the build and the app use: the headers the NGX shim
# includes, the static NGX loader, the DLSS, DLSS-RR and DLSS-FG runtime
# libraries, and the licence. The 1.3 GB of debug builds stay out.
_dlss=https://raw.githubusercontent.com/NVIDIA/DLSS/v$_dlssver
_dlss_headers=(nvsdk_ngx.h nvsdk_ngx_defs.h nvsdk_ngx_defs_dlssg.h nvsdk_ngx_defs_vk.h
               nvsdk_ngx_helpers.h nvsdk_ngx_helpers_cuda.h nvsdk_ngx_helpers_d3d.h
               nvsdk_ngx_helpers_dlssg_vk.h nvsdk_ngx_helpers_vk.h nvsdk_ngx_params.h
               nvsdk_ngx_params_dlssg.h nvsdk_ngx_vk.h)
_dlss_libs=(libnvidia-ngx-dlss.so.$_dlssver libnvidia-ngx-dlssd.so.$_dlssver
            libnvidia-ngx-dlssg.so.$_dlssver)
source=("$_pkgname-$pkgver.tar.gz::https://github.com/emaspa/open4k/archive/refs/tags/v$pkgver.tar.gz"
        "NVIDIA-RTX-SDK-LICENSE.txt::$_dlss/LICENSE.txt"
        "$_dlss/lib/Linux_x86_64/libnvsdk_ngx.a"
        "${_dlss_headers[@]/#/$_dlss/include/}"
        "${_dlss_libs[@]/#/$_dlss/lib/Linux_x86_64/rel/}")
noextract=("libnvsdk_ngx.a")
sha256sums=('70562df292ac6bd81e60227798c306420d7178c7798c2e7b9f6b6b742ef90483'
            'd4216e39ebef5f9b50a6712ebb37beeb5379862a67733a9999c651f21592aaf0'
            'd3c50bb0d9624fc35e502a8e929b8fc1e2b505017ebdb84c0d5b627e11a235df'
            'dc38e7467cf415379c9d12ae1b6e4a494c453ed92720fb53e92aecb523e7b848'
            'ea23f33497cd274860d1c25a97644fce807dcb0037c594547203343103fad03e'
            'c29765ab9e0125f9d724ae9811cc2abe03738d17486ec8eee80d78a1504549e1'
            '0a24d0861ace7d6b9362a67b7f08bea1b33ea123c5ce730b19133de8a891d031'
            '5bcbadfe7478b802cf6d3aca4dc5ddd7d0889b99726e69c63f9e9bd555f44471'
            'f2851a76107bdf4fbcb7b261f3c35573c312d8ecb4bc18fb02d9e2cec7705042'
            'ec75224f36ed6580baaf250fa83620405ad81a1d98c2c436654a0c9cf6a6b8ba'
            'b371d90b9f4372b9a415e68a0afbdc2f31b7b552e219a9637d848749bc965316'
            'c192bff72138f12f770db48e12c1d8f712dfc81ea0e8e055ebb27d8dd1b31623'
            '943bc8cc5cdae03b6303016fbad3183636f2335ae27a2d18776798c3b4efabbc'
            'c24fa5aa68ffa2808c828b75cfa32843f1606f80a145f84055ac450d7e6c74ad'
            '2d364ce7132881eb669e9498fd570d74cba563b1fbebc82c235f8e1ad2dd8b6d'
            '30982c937afed85c96b8d313323de9a650a2eec6de1bb0f714b21750f4ce98f6'
            'a5d59de18841f15779039dda567a15dd723ba737915f489271fdb5f109fbfb96'
            '574839cae01c835de4d5845c36ca9cf75361f8160bd52397142c36a24e29e6f7')

prepare() {
  # The SDK layout build.rs expects.
  rm -rf dlss-sdk
  mkdir -p dlss-sdk/include dlss-sdk/lib/Linux_x86_64/rel
  cp "${_dlss_headers[@]}" dlss-sdk/include/
  cp libnvsdk_ngx.a dlss-sdk/lib/Linux_x86_64/
  cp "${_dlss_libs[@]}" dlss-sdk/lib/Linux_x86_64/rel/

  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target OPEN4K_DLSS_SDK="$srcdir/dlss-sdk"
  cargo build -p open4k --frozen --release
}

check() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target OPEN4K_DLSS_SDK="$srcdir/dlss-sdk"
  cargo test -p open4k --frozen --release
}

package() {
  cd "$_pkgname-$pkgver"
  install -Dm755 target/release/open4k "$pkgdir/usr/bin/open4k"
  strip --strip-all "$pkgdir/usr/bin/open4k"
  # The app loads DLSS from ../lib/open4k next to its binary.
  for lib in "${_dlss_libs[@]}"; do
    install -Dm755 "$srcdir/dlss-sdk/lib/Linux_x86_64/rel/$lib" "$pkgdir/usr/lib/open4k/$lib"
  done
  install -Dm644 packaging/io.github.emaspa.open4k.desktop \
    "$pkgdir/usr/share/applications/io.github.emaspa.open4k.desktop"
  install -Dm644 packaging/io.github.emaspa.open4k.metainfo.xml \
    "$pkgdir/usr/share/metainfo/io.github.emaspa.open4k.metainfo.xml"
  install -Dm644 packaging/60-open4k-elgato.rules \
    "$pkgdir/usr/lib/udev/rules.d/60-open4k-elgato.rules"
  for size in 16 32 48 64 128 256; do
    install -Dm644 "packaging/icons/open4k-$size.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/open4k.png"
  done
  install -Dm644 packaging/icons/open4k.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/open4k.svg"
  install -Dm644 THIRD_PARTY_NOTICES.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.md"
  install -Dm644 "$srcdir/NVIDIA-RTX-SDK-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/NVIDIA-RTX-SDK-LICENSE.txt"
}
