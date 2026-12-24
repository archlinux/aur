# Maintainer: Noah (libreDucks) < noah at libreducks dot net >
pkgname=audio-tui
pkgver=0.3.1
pkgrel=1
pkgdesc="TUI audio mixer & control panel for PipeWire"
arch=('x86_64')
url="https://github.com/adelmonte/audio-tui"
license=('GPL-3.0-or-later')
depends=('pipewire'
         'libgcc')
makedepends=('cargo'
             'clang')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8a1da3c6ae90d07aabcd942a38000732893eb54979605aafe5fe80f15c298ce8')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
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
  cargo test --frozen --all-features
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm 0755 "target/release/audio-tui" -t "$pkgdir/usr/bin"
  install -Dm 0644 "README.md" -t "$pkgdir/usr/share/doc/$pkgname"
}
