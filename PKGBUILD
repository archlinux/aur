# Maintainer: prietus <prietus at live dot com>

pkgname=venus-git
_pkgname=venus
pkgver=0.1.0.r15.g0adc73d
pkgrel=1
pkgdesc="A tabbed terminal client for MPD with cover art, metadata, Tidal and Qobuz"
arch=(x86_64 aarch64)
url="https://github.com/prietus/venus"
license=(MIT)
depends=(
  glibc
  libgcc
)
makedepends=(
  cargo
  git
)
optdepends=(
  'mpd: the server, when it is on this computer'
)
# makepkg's "lto" would compile the C code of the TLS library (aws-lc)
# to something which the linker of Rust can not read; Cargo.toml asks
# for the link-time optimization of the Rust code by itself, and for
# a program without debug symbols
options=(!lto !debug)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  # the version in Cargo.toml, the number of commits, the commit
  printf '%s.r%s.g%s' \
    "$(sed -n 's/^version = "\(.*\)"$/\1/p' Cargo.toml | head -n 1)" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # with what was already built for the program
  cargo test --frozen --release
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/venus -t "$pkgdir/usr/bin"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
