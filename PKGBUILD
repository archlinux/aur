# Maintainer: Raphaël Doursenaud <raphael plus aur at doursenaud dot fr>

pkgname=cosmic-ext-connected
pkgver=0.10.0
pkgrel=1
pkgdesc='COSMIC desktop applet for phone connectivity via KDE Connect'
arch=('x86_64')
url="https://github.com/nwxnw/cosmic-ext-connected"
# FIXME: [UPSTREAM] Ambiguous GPL-3.0
license=('GPL-3.0-only')
depends=(
  'cosmic-panel'
  'hicolor-icon-theme'
  'kdeconnect'
  'libxkbcommon'
  'libgcc'
)
makedepends=(
  'cargo'
  'just'
  'patchelf'
)
optdepends=()
provides=()
conflicts=(
  "$pkgname-git"
  "$pkgname-bin"
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('920230d339bf60fbf0dcaf987ca87e2bea9099a990274743915cf8e99fcedff4')
install="$pkgname.install"

prepare() {
  cd "$pkgname-$pkgver"
  # just update
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname-$pkgver"
  # just build-release
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

check() {
  cd "$pkgname-$pkgver"
  #  just test
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --all-features --workspace
}

package() {
  cd "$pkgname-$pkgver"
  mkdir -p "$pkgdir/usr"
  just rootdir="$pkgdir" prefix=/usr install > "$pkgname-$pkgver-install.log"
  patchelf --remove-needed ld-linux-x86-64.so.2 "$pkgdir/usr/bin/cosmic-ext-connected"
}
