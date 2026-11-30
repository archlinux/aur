# Maintainer: LargeModGames <LargeModGames@gmail.com>
pkgname=mavi
pkgver=0.2.2
pkgrel=1
pkgdesc="MilkDrop presets for any music, drawn in your terminal"
arch=('x86_64')
url="https://github.com/LargeModGames/mavi"
license=('MIT')
depends=('alsa-lib' 'pipewire' 'vulkan-icd-loader' 'gcc-libs' 'glibc')
makedepends=('cargo' 'clang')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('349f7b1f0b40c2568e64712b386741588590bd53f5aecc08fdaa68724e6892c5')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked
}

build() {
  cd "$pkgname-$pkgver"
  # LTO flags drop a symbol of the libspa-sys wrapper that the PipeWire capture needs.
  export RUSTFLAGS="${RUSTFLAGS//-Clto=*/} -Clto=no"
  export CFLAGS="${CFLAGS//-flto*/}"
  export CXXFLAGS="${CXXFLAGS//-flto*/}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p mavi
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen -p mavi
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/mavi "$pkgdir/usr/bin/mavi"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
