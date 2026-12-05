pkgname=tlp-ui-rs
pkgver=0.1.0
pkgrel=1
pkgdesc="Desktop editor for TLP power management settings"
url="https://github.com/kralonur/tlp-ui-rs"
arch=('x86_64')
license=('MIT OR Apache-2.0')
depends=('tlp' 'polkit' 'gcc-libs' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
         'vulkan-icd-loader' 'wayland')
makedepends=('cargo' 'fontconfig')
options=('!debug' '!lto')

source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('150015c8f45b24c36e7840d3347b49b329c0d755c81f18b4a35c51b75d46dabe')

prepare() {
  cd "$srcdir/$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm755 target/release/tlp-ui-rs "$pkgdir/usr/bin/tlp-ui-rs"
  sed 's|^Exec=.*|Exec=/usr/bin/tlp-ui-rs|' packaging/io.github.tlp_ui_rs.desktop |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/io.github.tlp_ui_rs.desktop"
  install -Dm644 data/io.github.tlp_ui_rs.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.tlp_ui_rs.svg"
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
