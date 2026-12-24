# Maintainer: Merijn Hooghwerff <mer dot hooghwerff at gmail dot com>
pkgname=gsr-rewind
pkgver=0.1.0
pkgrel=1
pkgdesc="Rewind: replay buffer, clip library with game detection, and trimmer for gpu-screen-recorder"
arch=('x86_64' 'aarch64')
url="https://github.com/MrSpace6488/gsr-rewind"
license=('MIT')
depends=(
  'gpu-screen-recorder'
  'ffmpeg'
  'webkit2gtk-4.1'
  'gtk3'
  'libayatana-appindicator'
  'gst-plugins-base'
  'gst-plugins-good'
  'gst-plugins-bad'
  'hicolor-icon-theme'
)
makedepends=('cargo')
optdepends=(
  'gst-libav: smoother in-app video playback'
  'gst-plugin-va: hardware-accelerated in-app video playback'
  'libnotify: desktop notifications when a clip is saved'
  'pipewire: save sound via pw-play (or libpulse for paplay)'
)
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8dc2ca773199896f0b2cf84a6edc916928b3f77d4884ac98b0fb066e204a1a35')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # keep build paths out of the binary (panic messages embed source paths)
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src/$pkgname --remap-path-prefix=${CARGO_HOME:-$HOME/.cargo}=/cargo"
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/gsr-rewind "$pkgdir/usr/bin/gsr-rewind"
  install -Dm644 packaging/io.github.gsrrewind.desktop "$pkgdir/usr/share/applications/io.github.gsrrewind.desktop"
  install -Dm644 icons/32x32.png   "$pkgdir/usr/share/icons/hicolor/32x32/apps/gsr-rewind.png"
  install -Dm644 icons/128x128.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/gsr-rewind.png"
  install -Dm644 icons/icon.png    "$pkgdir/usr/share/icons/hicolor/256x256/apps/gsr-rewind.png"
  install -Dm644 icons/icon.svg    "$pkgdir/usr/share/icons/hicolor/scalable/apps/gsr-rewind.svg"
  install -Dm644 LICENSE   "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
