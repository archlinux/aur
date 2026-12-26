# Maintainer: jarbowski <jarbowski@laposte.net>
pkgname=luppolo
pkgver=0.3.2
pkgrel=1
pkgdesc="Real-time multi-track audio looper for guitar (or any instrument), built on PipeWire/JACK"
arch=('x86_64')
url="https://codeberg.org/n-malo/Luppolo"
license=('MIT')
depends=(
  alsa-lib
  dbus
  gcc-libs
  glibc
  hicolor-icon-theme
  'libjack.so=0-64'
  libglvnd
  libxkbcommon
  vulkan-icd-loader
  wayland
)
makedepends=(
  cargo
  jack
  pkgconf
)
optdepends=(
  'pipewire-jack: recommended JACK implementation, through PipeWire'
  'jack2: standalone JACK server'
  'xdg-desktop-portal: file dialogs and desktop dark/light theme detection'
  'libx11: X11 session support'
  'libxcb: X11 session support'
  'libxi: X11 session support'
  'libxcursor: X11 session support'
  'libxkbcommon-x11: X11 keyboard support'
  'ttf-jetbrains-mono-nerd: JetBrainsMono Nerd Font for the bar/beat readout'
  'qpwgraph: patchbay to inspect and adjust the JACK connections'
  'hydrogen: drum machine Luppolo can sync to over JACK transport'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('c5cb86533713fe46247a8b077ed7e7c72a8bf2729b1d452beec6c5d0f16f06ba')

prepare() {
  cd "$srcdir/$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$srcdir/$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$srcdir/$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$srcdir/$pkgname"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "assets/page.codeberg.n_malo.Luppolo.desktop" \
    "$pkgdir/usr/share/applications/page.codeberg.n_malo.Luppolo.desktop"
  install -Dm644 assets/icon.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/page.codeberg.n_malo.Luppolo.png"
  install -Dm644 "flatpak/page.codeberg.n_malo.Luppolo.metainfo.xml" \
    "$pkgdir/usr/share/metainfo/page.codeberg.n_malo.Luppolo.metainfo.xml"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
