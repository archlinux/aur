# Maintainer: ayoubdya <ayoubdya@gmail.com>

pkgname=nanocr
pkgver=0.1.1
pkgrel=2
pkgdesc="Screen-region and image OCR with PP-OCRv6 small on ONNX Runtime"
arch=('x86_64')
url="https://github.com/ayoubdya/nanocr"
license=('MIT')
options=('!lto' '!debug')
depends=('gcc-libs' 'glibc' 'tar')
makedepends=('cargo')
optdepends=(
  'wl-clipboard: copy recognized text to the Wayland clipboard'
  'slurp: select a screen region on wlroots compositors (Hyprland, Sway, ...)'
  'grim: capture the selected region on wlroots compositors'
  'spectacle: capture the selected region on KDE Plasma'
  'gnome-screenshot: capture the selected region on GNOME'
  'glib2: GNOME Shell D-Bus screenshot capture (gdbus)'
  'libnotify: desktop notifications (notify-send)'
  'xclip: fallback clipboard tool'
  'xsel: fallback clipboard tool'
)
source=("$pkgname-$pkgver.tar.gz::https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate")
sha256sums=('13cb88f37e84cc3808ea46e09589bcb7f426610c2493ec27fd846bbcfae638ac')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgname-$pkgver"
  cargo build --frozen --locked --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/nanocr "$pkgdir/usr/bin/nanocr"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
