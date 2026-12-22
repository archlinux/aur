# Maintainer: Kewl <xrjy@nygb.rh.bet(rot13)>
pkgname=genwallet-git
pkgver=0.8.11.r78.c0bb56e
pkgrel=1
pkgdesc="Ethereum vanity wallet generator with pattern matching (CPU with AVX2)"
arch=('x86_64')
url="https://github.com/kewlfft/genwallet"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'git')
provides=('genwallet')
conflicts=('genwallet')
options=('!debug')  # stripped release build: a -debug package would be empty
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  printf "%s.r%s.%s" "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  # makepkg's RUSTFLAGS would override the project's target-cpu=native (.cargo/config.toml).
  unset RUSTFLAGS
  cargo build --frozen --release
}

check() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  unset RUSTFLAGS
  cargo test --frozen --release
}

package() {
  cd "$pkgname"
  install -Dm755 target/release/genwallet -t "$pkgdir/usr/bin"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
