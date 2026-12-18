# Maintainer: Real-Yash
pkgname=capture-lite
pkgver=0.1
pkgrel=1
pkgdesc="Lightweight Linux screen recorder (GTK4/libadwaita)"
arch=('x86_64')
url="https://github.com/Real-Yash/capture"
license=('MIT')
depends=('gtk4' 'libadwaita' 'ffmpeg' 'pipewire' 'pipewire-pulse')
optdepends=(
  'wf-recorder: Wayland fallback recorder when ffmpeg lacks PipeWire support'
  'xdg-desktop-portal: Wayland screencast portal'
  'xdg-desktop-portal-hyprland: Hyprland portal backend'
  'slurp: region selection helpers'
  'grim: screenshot helpers'
)
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::https://github.com/Real-Yash/capture/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('e8dae16b71dd74a26c7c456e8a989d631393aca92e650576bcd41c33e2a73225')

build() {
  cd "$srcdir/capture-$pkgver"
  export CARGO_TARGET_DIR=target
  cargo build --release --locked
}

package() {
  cd "$srcdir/capture-$pkgver"
  install -Dm755 target/release/capture-lite "$pkgdir/usr/bin/capture-lite"
  install -Dm644 capture.desktop "$pkgdir/usr/share/applications/dev.capture.CaptureLite.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
