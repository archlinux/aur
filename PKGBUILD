# Maintainer: Olaf Wriggers <olaf@olwig.xyz>

pkgname=snappea-git
pkgver=1.6.0.r1.gda0fed0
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
provides=('snappea')
conflicts=('snappea')
#options=('!lto')
source=("snappea::git+https://github.com/hojjatabdollahi/snappea.git")
sha256sums=('SKIP')

pkgver() {
  cd snappea
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd snappea
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd snappea
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  just build-release --frozen
}

package() {
  cd snappea
  just rootdir="$pkgdir" install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
