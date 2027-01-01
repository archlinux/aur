# Maintainer: sachesi <xsachesi@pm.me>

# pkgver and sha256sums are filled in by .github/workflows/aur.yml for each release.
pkgname=meridian-blink
_name=blink
pkgver=0.12.2
pkgrel=1
pkgdesc='Markdown editor with a live preview for the Meridian desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/hexmoss-dev/blink'
license=('GPL-3.0-or-later' 'OFL-1.1')
depends=('meridian-desktop' 'cairo' 'pango' 'glib2' 'fontconfig' 'wayland' 'libxkbcommon' 'vulkan-icd-loader' 'hicolor-icon-theme' 'libgcc' 'glibc')
makedepends=('cargo' 'just')
provides=('blink')
conflicts=('blink' 'blink-markdown')
# Cargo.toml enables strip = true in release, so makepkg's debug package would be empty.
options=('!debug')
source=("$_name-$pkgver.tar.gz::$url/archive/v$pkgver/$_name-$pkgver.tar.gz")
sha256sums=('ac1a03916633d5c9b7c46ae4c8154a4cd4ddcc28da53632d600973daac6dae13')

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
  local ofl
  ofl=$(find "${CARGO_HOME:-$HOME/.cargo}/registry/src" -path '*/ratex-katex-fonts-*/fonts/OFL.txt' -print -quit)
  install -Dm644 "$ofl" "$pkgdir/usr/share/licenses/$pkgname/KaTeX-OFL.txt"
}
