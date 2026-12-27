# Maintainer: Tyler Thompson <dhopcs@proton.me>

pkgname=serial-monitor-rust
_pkgname=serial-monitor-rust
pkgver=0.3.6
pkgrel=1
pkgdesc="Serial Monitor and Plotter written in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/hacknus/serial-monitor-rust"
license=('GPL3')
options=('!lto')
depends=(
  'libgcc'
  'libglvnd'
  'libudev.so'
  'libx11'
  'libxcb'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrender'
  'wayland'
)
makedepends=(
  'rust'
  'cargo'
  'pkg-config'
)
conflicts=('serial-monitor-rust-bin' 'serial-monitor-rust-git')
source=("$_pkgname-$pkgver.zip::https://github.com/hacknus/serial-monitor-rust/archive/v$pkgver.zip")
sha256sums=('b0cf6ced0874f893fc71da034a54f588c1af34d09edca54c300ff1b1e75565fd')

prepare() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$_pkgname-$pkgver"

  install -Dm755 "target/release/serial-monitor-rust" "$pkgdir/usr/bin/serial-monitor-rust"

  if [ -f "icons/install.png" ]; then
    install -Dm644 "icons/install.png" "$pkgdir/usr/share/pixmaps/serial-monitor.png"
  fi

  install -dm755 "$pkgdir/usr/share/applications"
  cat > "$pkgdir/usr/share/applications/serial-monitor.desktop" << EOF
[Desktop Entry]
Type=Application
Name=Serial Monitor
GenericName=Serial Monitor
Comment=Serial Monitor and Plotter
Icon=serial-monitor
Exec=serial-monitor-rust
Terminal=false
Categories=Development;Electronics;
EOF
}
