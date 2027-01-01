# Maintainer: aero <sathwik4444@gmail.com>
pkgname=aero-sync-git
pkgver=2.0.0.r17.g5cbe230
pkgrel=1
pkgdesc="Low-latency Wayland screen-to-keyboard RGB synchronization for ASUS Aura laptops"
arch=('x86_64')
url="https://github.com/sathwik4444/aerosync"
license=('MIT')
depends=(
  'asusctl'
  'gstreamer'
  'gst-plugins-base'
  'gst-plugins-good'
  'gst-plugin-pipewire'
  'wayland'
  'mesa'
  'libdrm'
  'libglvnd'
)
makedepends=(
  'cargo'
  'git'
  'gcc'
  'pkgconf'
  'wayland-protocols'
)
optdepends=(
  'gst-plugin-va: hardware-accelerated VA-API capture for Mutter/Portal backends'
  'xdg-desktop-portal: universal Wayland screen-cast fallback backend'
)
provides=('aero-sync')
conflicts=('aero-sync')
source=("${pkgname}::git+https://github.com/sathwik4444/aerosync.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  local ver
  ver=$(grep -m1 '^version = ' Cargo.toml | cut -d'"' -f2)
  printf "%s.r%s.g%s" "${ver:-2.0.0}" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

check() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release --all-features
}

package() {
  cd "$pkgname"
  install -Dm755 target/release/aero-sync "$pkgdir/usr/bin/aero-sync"
  install -Dm644 aero-sync.service "$pkgdir/usr/lib/systemd/user/aero-sync.service"
  install -Dm644 contrib/99-aero-sync-leds.rules "$pkgdir/usr/share/doc/$pkgname/99-aero-sync-leds.rules"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
