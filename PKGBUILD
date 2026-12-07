# Maintainer: Emanuele Sparvoli <sparvoli@gmail.com>
pkgname=open4k
pkgver=0.2.0
pkgrel=1
pkgdesc="Viewer and recorder for HDMI capture cards with GPU upscaling, frame generation and Elgato 4K X/4K S controls"
arch=('x86_64')
url="https://github.com/emaspa/open4k"
license=('GPL-3.0-or-later' 'MIT')
depends=('gstreamer' 'gst-plugins-base' 'gst-plugins-base-libs' 'gst-plugins-good' 'glib2'
         'libusb' 'systemd-libs' 'vulkan-icd-loader' 'libxkbcommon' 'wayland'
         'libx11' 'libxcursor' 'libxi' 'libxrandr' 'hicolor-icon-theme')
makedepends=('cargo' 'pkgconf')
optdepends=('gst-plugins-bad-libs: NVENC encoders'
            'gst-plugin-va: VA-API encoders'
            'gst-plugins-bad: SVT-AV1 and x265 encoders'
            'gst-plugins-ugly: x264 encoder'
            'gst-libav: AAC audio for MP4 recordings'
            'gst-plugin-pipewire: PipeWire audio sources')
install=open4k.install
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::https://github.com/emaspa/open4k/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('63eacc31e95632159e01a380394e92865d94db8c7fe64956daa04a59eb14eecd')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

# DLSS is left out: NVIDIA's SDK cannot be distributed with GPL code.
# Building from a checkout with the SDK beside it (see the README) adds it.
build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build -p open4k --frozen --release --no-default-features
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test -p open4k --frozen --release --no-default-features
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/open4k "$pkgdir/usr/bin/open4k"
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
}
