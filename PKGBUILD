# Maintainer: Nico <d3sox at protonmail dot com>

pkgname=eitype
pkgver=0.2.3
pkgrel=2
pkgdesc='Type text on Wayland through the Emulated Input protocol'
arch=('x86_64')
url='https://github.com/Adam-D-Lewis/eitype'
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libxkbcommon')
makedepends=('cargo')
source=("https://static.crates.io/crates/eitype/eitype-${pkgver}.crate")
sha256sums=('0b6945454a70d90ea867cfb831b95fa6127960f017ea6faf8e252498ea25ec5a')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --no-default-features
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --no-default-features
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/eitype" "$pkgdir/usr/bin/eitype"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
