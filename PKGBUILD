# Maintainer: Vee Satayamas <veerpub@pm.me>

pkgname=nevi
pkgver=0.4.1
pkgrel=1
pkgdesc='Fast terminal editor inspired by Neovim and Zed, written in Rust'
arch=(x86_64)
url=https://github.com/anthonyamaro15/nevi
license=(MIT)
depends=(
  glibc
  nodejs
  openssl
  zlib
  libx11
  libxcb
)
makedepends=(
  base-devel
  cargo
  cmake
  pkgconf
  rust
)
source=(${pkgname}-${pkgver}.tar.gz::$url/archive/v${pkgver}.tar.gz)
sha256sums=(850617c494461d741a2f9ba440028c6952da572246fd534f67744657e928a6fe)
options=('!lto')

prepare() {
  cd $pkgname-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd $pkgname-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

check() {
  cd $pkgname-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --all-features
}

package() {
  cd $pkgname-$pkgver
  install -Dm0755 -t "$pkgdir/usr/bin" "target/release/$pkgname"
}
