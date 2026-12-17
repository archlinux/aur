# Maintainer: Senne Malcorps <sennemalcorps at gmail dot com>

# Template for the AUR package: packaging/aur/prepare.sh fills in pkgver,
# pkgrel and the checksum for a release (see packaging/aur/README.md).
pkgname=restroke
pkgver=0.1.1
pkgrel=1
pkgdesc='Easystroke-style mouse gestures for Wayland: hold a button, draw a shape, run an action'
arch=('x86_64' 'aarch64')
url='https://github.com/sproclavism/restroke'
license=('GPL-3.0-or-later')
depends=(
  'cairo'
  'fontconfig'
  'gcc-libs'
  'glib2'
  'glibc'
  'gtk4'
  'libxkbcommon'
)
makedepends=('cargo')
optdepends=(
  'hyprland: window targeting (per-app gestures) and trail at the cursor'
  'libnotify: notify-send, used by the example gestures of the default config'
  'wtype: typing text and layout-dependent shortcuts from gesture commands'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('77d6e288c0d9d25442b764d536b0d1bfe6cf93810cd249948fc76090e9418e5b')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --features gui
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --features gui
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 target/release/restroke target/release/restroke-gui -t "$pkgdir/usr/bin/"

  # Access to mice, touchpads and uinput for the user at the seat. pacman's
  # udev hook reloads and triggers the rules after installation.
  install -Dm644 contrib/70-restroke.rules contrib/71-restroke-touchpad.rules \
    -t "$pkgdir/usr/lib/udev/rules.d/"

  install -Dm644 contrib/restroke-gui.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 contrib/restroke-gui.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"

  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
