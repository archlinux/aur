# Maintainer: lhl <lhl@randomfoo.net>

pkgname=amdtop
pkgver=0.3.0
pkgrel=1
pkgdesc='A btop/nvitop-style system monitor for AMD GPUs, CPUs, and XDNA NPUs'
arch=('x86_64')
url='https://github.com/lhl/amdtop'
license=('Apache-2.0')
depends=('glibc' 'libdrm' 'libgcc')
makedepends=('cargo')
source=(
  "$pkgname-$pkgver.tar.gz::https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate"
)
b2sums=('752360219b3ccca6310aa2f68461596875cbe2a40962c5eb79bcfce160f5eb612cc54c55540ba3df3c5bc2877a61daac7a2c7f995b57ad3dfed4ee2e61b2058a')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --all-targets --all-features
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm0755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm0644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm0644 THIRD_PARTY.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY.md"
}
