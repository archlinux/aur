# Generated from KBUILD.kl by maur; do not edit by hand.
# Maintainer: s-k <aur at kzhrv most-common gtld>
pkgname=maur-tangled
pkgver=0.2.1
pkgrel=1
pkgdesc='Tangled / AT Protocol companion bridge for maur'
arch=('x86_64')
url='https://tangled.org/kzhrv.tngl.sh/maur'
license=('Apache-2.0')
depends=(
  'git'
  'glibc'
  'libgcc'
)
makedepends=(
  'cargo'
  'cmake'
)
optdepends=('maur: sandboxed Arch Linux multi-forge package orchestrator')
options=(
  '!debug'
  '!lto'
  '!strip'
)
source=("maur-${pkgver}.tar.gz::https://github.com/kzhrv/maur/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('a85e090281192fcecb0ab3bb8ce6a716035799c64f42e15fb48f8097457fd6aa')
xdata=(
  'tangled.feedback.title=package-feedback'
  'tangled.feedback.uri=at://did:plc:uu2wao4zpd4k47fadquzyra7/org.tangled.track.ticket/1'
)

export LC_CTYPE=C.UTF-8

prepare() {
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  install -d "$SRCDIR/.cargo-home"
  export CARGO_HOME="$SRCDIR/.cargo-home"
  cd "$SRCDIR/maur-$VER/tangled"
  cargo fetch --locked
}

build() {
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  export CARGO_HOME="$SRCDIR/.cargo-home"
  export RUSTFLAGS="--remap-path-prefix=$SRCDIR=."
  cd "$SRCDIR/maur-$VER/tangled"
  cargo build --release --offline --locked "--target-dir=$SRCDIR/target"
}

check() {
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  export CARGO_HOME="$SRCDIR/.cargo-home"
  export RUSTFLAGS="--remap-path-prefix=$SRCDIR=."
  cd "$SRCDIR/maur-$VER/tangled"
  cargo test --lib --offline --locked "--target-dir=$SRCDIR/target"
}

package() {
  local NAME="$pkgname"
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  local PKGDIR="$pkgdir"
  local BIN="$PKGDIR/usr/bin/maur-tangled"
  install -Dm755 "$SRCDIR/target/release/maur-tangled" "$BIN"
  strip --strip-unneeded "$BIN"
  ln -s maur-tangled "$PKGDIR/usr/bin/tangled-maur"
  install -Dm644 "$SRCDIR/maur-$VER/LICENSE" "$PKGDIR/usr/share/licenses/$NAME/LICENSE"
}
