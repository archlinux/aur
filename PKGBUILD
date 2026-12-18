# Maintainer: Danilo Bargen <aur at dbrgn dot ch>
pkgname=alejandra
pkgver=6.0.1
pkgrel=1
pkgdesc="The Uncompromising Nix Code Formatter"
url="https://github.com/kamadorueda/alejandra"
license=('Unlicense')
makedepends=('rust' 'cargo')
depends=()
options=(!lto)
arch=('x86_64' 'armv6h' 'armv7h' 'aarch64')
source=("alejandra-${pkgver}.tar.gz::https://github.com/kamadorueda/alejandra/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('48155e5056eac93d5c25f92ef9668f3334f52ddb49fb7d688f7b6f2155076a18')

prepare() {
  cd "$pkgname-$pkgver" || exit 1

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver" || exit 1

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver" || exit 1

  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --all-features
}

package() {
  cd "$pkgname-$pkgver" || exit 1

  install -Dm0755 -o root -g root -t "$pkgdir/usr/bin" "target/release/${pkgname}"
}

# vim:set ts=2 sw=2 et:
