# Maintainer: sachesi <xsachesi@pm.me>

# pkgver and sha256sums are filled in by .github/workflows/aur.yml for each release.
pkgname=meridian-tally
_name=tally
pkgver=0.2.2
pkgrel=1
pkgdesc='Desktop calculator with exact base-10 arithmetic'
arch=('x86_64' 'aarch64')
url='https://github.com/hexmoss-dev/tally'
license=('GPL-3.0-or-later')
depends=('meridian-desktop' 'fontconfig' 'wayland' 'libxkbcommon' 'vulkan-icd-loader' 'hicolor-icon-theme' 'libgcc' 'glibc')
makedepends=('cargo' 'just')
provides=('tally')
conflicts=('tally')
source=("$_name-$pkgver.tar.gz::$url/archive/v$pkgver/$_name-$pkgver.tar.gz")
sha256sums=('ab3089261b9dbc65bde6a058c52632876e3e4109be2a4fd5f9f899c23c2d4162')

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
