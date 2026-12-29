# Maintainer: Olaf Wriggers <olaf@olwig.xyz>

pkgname=snappea
pkgver=1.6.0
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
sha256sums=('86c514c954288c2386a7ad8554fb9544a28adff569ffdfbf4cd9b4f842086e07')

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
