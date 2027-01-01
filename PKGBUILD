# Maintainer: sachesi <xsachesi@pm.me>

# pkgver and sha256sums are filled in by .github/workflows/aur.yml for each release.
pkgname=meridian-caret
_name=caret
pkgver=0.7.3
pkgrel=1
pkgdesc='GPU-rendered terminal for Wayland'
arch=('x86_64' 'aarch64')
url='https://github.com/hexmoss-dev/caret'
license=('GPL-3.0-or-later')
depends=('meridian-desktop' 'fontconfig' 'wayland' 'libxkbcommon' 'vulkan-icd-loader' 'hicolor-icon-theme' 'libgcc' 'glibc')
makedepends=('cargo' 'shaderc' 'just')
checkdepends=('ttf-liberation')
optdepends=('xdg-terminal-exec: launch from applications that ask for the default terminal')
provides=('caret')
conflicts=('caret' 'caret-git')
source=("$_name-$pkgver.tar.gz::$url/archive/v$pkgver/$_name-$pkgver.tar.gz")
sha256sums=('aa7d6be02274948e954cfbf7d6fb33dd32a8328441d72c3b0f03271177ae61a1')

prepare() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  LIBEXECDIR=/usr/lib/meridian cargo build --frozen --release --workspace
}

check() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  LIBEXECDIR=/usr/lib/meridian cargo test --frozen --workspace
}

package() {
  cd "$_name-$pkgver"
  DESTDIR="$pkgdir" JUST_TEMPDIR="$srcdir" just prefix=/usr install
}
