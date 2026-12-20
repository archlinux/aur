# Maintainer: ayoubdya <ayoubdya@gmail.com>

pkgname=nanocr
pkgver=0.1.2
pkgrel=1
pkgdesc='Screen-region and image OCR with PP-OCRv6 small on ONNX Runtime'
arch=('x86_64')
url='https://github.com/ayoubdya/nanocr'
license=('MIT')
# !lto: Arch's global LTO flags break linking ring's bundled assembly.
# !debug: the crate strips its release binary (`strip = true`), so a debug
#         package would be empty.
options=('!lto' '!debug')
depends=('gcc-libs' 'glibc' 'gzip' 'tar')
makedepends=('cargo')
optdepends=(
  'wl-clipboard: copy recognized text to the Wayland clipboard'
  'slurp: select a screen region on wlroots compositors (Hyprland, Sway, ...)'
  'grim: capture the selected region on wlroots compositors'
  'hyprpicker: freeze the screen while selecting a region on Hyprland'
  'spectacle: capture the selected region on KDE Plasma'
  'gnome-screenshot: capture the selected region on GNOME'
  'glib2: GNOME Shell D-Bus screenshot capture (gdbus)'
  'libnotify: desktop notifications (notify-send)'
  'xclip: fallback clipboard tool'
  'xsel: fallback clipboard tool'
)
source=("$pkgname-$pkgver.tar.gz::https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate")
sha256sums=('76e1a6ca69ac54c1601ca6d4aa694c4befb1d6d7b302093d3c3ea88c2fdb1460')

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
  cargo test --frozen --all-features
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
  install -Dm0644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
