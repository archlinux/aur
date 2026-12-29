# Maintainer: Olaf Wriggers <olaf@olwig.xyz>

pkgname=snappea
pkgver=1.5.0
pkgrel=1
pkgdesc="Screenshot and screen recording tool for the COSMIC DE with annotation capabilities"
arch=('x86_64' 'aarch64')
url="https://github.com/hojjatabdollahi/snappea"
license=('GPL-3.0-only')
depends=(
  'ffmpeg'
  'gstreamer'
  'gst-plugins-base-libs'
  'libxkbcommon'
  'wayland'
)
makedepends=(
  'cargo'
  'clang'
  'git'
  'just'
  'pkgconf'
)
optdepends=(
  'tesseract: OCR / text recognition support'
  'tesseract-data-eng: English language data (required for OCR)'
  'gifski: better quality GIF export'
  'gst-plugins-good: additional media formats'
  'gst-plugins-bad: more codecs and formats'
  'gst-libav: libav based codecs'
)
conflicts=('snappea-git')
#options=('!lto')
source=("$pkgname-$pkgver.tar.gz::https://github.com/hojjatabdollahi/snappea/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e14a09548e630d3e43e70123e24a8d54d99ac37c5bc1bd61e35280a7cff71188')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  just build-release --frozen
}

package() {
  cd "$pkgname-$pkgver"
  just rootdir="$pkgdir" install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
