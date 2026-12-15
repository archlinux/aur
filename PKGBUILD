# Maintainer: Hocking Lee <hockinglee@gmail.com>

pkgname=deepin-screen-recorder-rust
pkgver=0.1.0
pkgrel=1
pkgdesc='Rust and GTK 4 reimplementation of Deepin Screen Recorder with screenshot annotation and audio mixing'
arch=('x86_64')
url='https://github.com/hocking-lee/screen-recorder-rust'
license=('GPL-3.0-or-later')
depends=(
  'cairo' 'ffmpeg' 'gdk-pixbuf2' 'glib2' 'glibc' 'gstreamer' 'gtk4>=4.12'
  'libgcc' 'libnotify' 'libpulse' 'pango'
)
makedepends=('cargo' 'git')
optdepends=(
  'gst-plugins-good: X11 capture, audio and WebM with GStreamer'
  'gst-plugins-bad: H.264 parsing with GStreamer'
  'gst-plugins-ugly: H.264 encoding with GStreamer'
  'gst-libav: AAC encoding with GStreamer'
  'gst-plugin-pipewire: Wayland recording'
  'xdg-desktop-portal: Wayland screenshot and screencast portals'
  'tesseract: local optical character recognition'
  'tesseract-data-eng: English recognition'
  'tesseract-data-chi_sim: simplified Chinese recognition'
)
provides=('deepin-screen-recorder' 'deepin-screenshot')
conflicts=('deepin-screen-recorder' 'deepin-screenshot')
options=('!debug' '!lto')
_commit=df19ed352f403242b3a82ba81d5c31dd3c149259
source=("$pkgname-$pkgver::git+$url.git#commit=$_commit")
sha256sums=('a53bb3594ef1c9c9445adbb79dfe0d0bcd34b84da183c3c53deb3bec33a13c06')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  local -x RUSTFLAGS="$RUSTFLAGS --remap-path-prefix=$srcdir=/usr/src"
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  local -x RUSTFLAGS="$RUSTFLAGS --remap-path-prefix=$srcdir=/usr/src"
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target CARGO_NET_OFFLINE=true
  local -x RUSTFLAGS="$RUSTFLAGS --remap-path-prefix=$srcdir=/usr/src"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/" README.md COMPATIBILITY.md
}
