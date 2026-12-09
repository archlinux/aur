# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=ente-cli
pkgver=0.4.8
pkgrel=1
pkgdesc="A Command Line Utility for exporting data from Ente."
arch=('x86_64' 'aarch64')
url="https://ente.com"
license=('GPL-3.0-or-later')
depends=(
  'dbus'
  'glibc'
  'libgcc'
  'openssl'
)
makedepends=('cargo')
source=("https://github.com/ente/ente/archive/refs/tags/$pkgname-v$pkgver.tar.gz")
sha256sums=('994a0db20aa2f124e32e05644c8868b543c559031d14b653447fdb2c37597f95')

prepare(){
  cd "ente-$pkgname-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --manifest-path rust/Cargo.toml --locked --target host-tuple
}

build() {
  cd "ente-$pkgname-v$pkgver/rust"
  CFLAGS+=" -ffat-lto-objects"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CARGO_PROFILE_RELEASE_LTO=true
  export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
  cargo build --frozen --release -p "$pkgname" --bin ente
}

package() {
  cd "ente-$pkgname-v$pkgver"
  install -Dm755 rust/target/release/ente -t "$pkgdir/usr/bin/"
}
