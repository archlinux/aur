# Maintainer: sachesi <xsachesi@pm.me>

# pkgver and sha256sums are filled in by .github/workflows/aur.yml for each release.
pkgname=meridian-pulse
_name=pulse
pkgver=0.7.1
pkgrel=1
pkgdesc='Audio player of the Meridian desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/hexmoss-dev/pulse'
license=('GPL-3.0-or-later')
depends=('meridian-desktop' 'libpipewire' 'dbus' 'fontconfig' 'wayland' 'libxkbcommon' 'vulkan-icd-loader' 'hicolor-icon-theme' 'libgcc' 'glibc')
makedepends=('cargo' 'clang' 'cmake' 'just')
provides=('pulse')
conflicts=('pulse')
# ring and opusic-sys compile C code in; the Rust linker cannot read the objects makepkg's LTO produces.
options=('!lto')
source=("$_name-$pkgver.tar.gz::$url/archive/v$pkgver/$_name-$pkgver.tar.gz")
sha256sums=('7993f37850ecc77a106549d75cccbff441ae867421a3923ffca19f63ea7fb96a')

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
