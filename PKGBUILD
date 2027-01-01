# Maintainer: sachesi <xsachesi@pm.me>

# pkgver and sha256sums are filled in by .github/workflows/aur.yml for each release.
pkgname=meridian-reel
_name=reel
pkgver=0.5.2
pkgrel=1
pkgdesc='Video player of the Meridian desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/hexmoss-dev/reel'
license=('GPL-3.0-or-later')
depends=('meridian-desktop' 'libpipewire' 'fontconfig' 'wayland' 'libxkbcommon' 'vulkan-icd-loader' 'hicolor-icon-theme' 'libgcc' 'glibc')
makedepends=('cargo' 'clang' 'cmake' 'just')
checkdepends=('openh264')
optdepends=(
  'dav1d: software AV1 video decoding'
  'libde265: software HEVC video decoding'
  'openh264: software H.264 video decoding'
  'yt-dlp: stream online video URLs'
)
provides=('reel')
conflicts=('reel')
# ring and opusic-sys compile C code in; the Rust linker cannot read the objects makepkg's LTO produces.
options=('!lto')
source=("$_name-$pkgver.tar.gz::$url/archive/v$pkgver/$_name-$pkgver.tar.gz")
sha256sums=('99081e995401f127cd265c4460999ba409be18724b17b212d116461fb1abc7bb')

prepare() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  LIBEXECDIR=/usr/lib/meridian cargo build --frozen --release
}

check() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  LIBEXECDIR=/usr/lib/meridian cargo test --frozen
}

package() {
  cd "$_name-$pkgver"
  DESTDIR="$pkgdir" JUST_TEMPDIR="$srcdir" just prefix=/usr install
}
