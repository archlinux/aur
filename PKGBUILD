# Maintainer: kralonur

pkgname=tlp-ui-rs
pkgver=0.2.0
pkgrel=2
pkgdesc="Desktop editor for TLP power management settings"
arch=('x86_64')
url="https://github.com/kralonur/tlp-ui-rs"
license=('MIT OR Apache-2.0')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxcb' 'libxkbcommon'
         'libxkbcommon-x11' 'polkit' 'tlp' 'vulkan-icd-loader' 'wayland')
makedepends=('cargo' 'fontconfig')
options=('!debug' '!lto')

source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('5c951cbb88ae7dca28800f4cb0164b617d106ad58cf9d4771802dd09337042a3')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # Keep generated Rust source paths independent of the build directory.
  export RUSTFLAGS="$RUSTFLAGS --remap-path-prefix=$srcdir=/usr/src/debug/$pkgname"
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/tlp-ui-rs "$pkgdir/usr/bin/tlp-ui-rs"
  sed 's|^Exec=.*|Exec=/usr/bin/tlp-ui-rs|' packaging/io.github.tlp_ui_rs.desktop |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/io.github.tlp_ui_rs.desktop"
  install -Dm644 data/io.github.tlp_ui_rs.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.tlp_ui_rs.svg"
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
