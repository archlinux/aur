# Maintainer: sachesi <xsachesi@pm.me>

# pkgver and sha256sums are filled in by .github/workflows/aur.yml for each release.
pkgname=meridian-frame
_name=frame
pkgver=0.5.2
pkgrel=1
pkgdesc='Picture viewer of the Meridian desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/hexmoss-dev/frame'
license=('GPL-3.0-or-later')
depends=('meridian-desktop' 'fontconfig' 'wayland' 'libxkbcommon' 'vulkan-icd-loader' 'hicolor-icon-theme' 'libgcc' 'glibc')
makedepends=('cargo' 'just')
checkdepends=('dav1d' 'libde265')
optdepends=(
  'dav1d: decode AVIF pictures'
  'libde265: decode HEIF pictures'
)
provides=('frame')
conflicts=('frame')
source=("$_name-$pkgver.tar.gz::$url/archive/v$pkgver/$_name-$pkgver.tar.gz")
sha256sums=('47fbd22e023688083236a4d8b54acd2a22ae06462325136b440487a74e684746')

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
