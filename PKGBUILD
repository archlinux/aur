pkgname=zestloops
pkgver=0.1.0
pkgrel=1
pkgdesc="Pattern-based music production program with a mixer, instruments, effects and CLAP/VST3/VST2/LV2/LADSPA plugins"
arch=('x86_64')
url="https://github.com/lemonxah/zestloops"
license=('GPL-3.0-only' 'MIT')
groups=('pro-audio')
options=('!lto' '!debug')
depends=(
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'jack'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrandr'
  'lilv'
  'serd'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'ffmpeg: export as Ogg Vorbis, Opus and MP3'
  'gtk3: windows of LV2 plugins made with GTK 3'
  'lame: export as MP3 without ffmpeg'
  'pipewire-jack: sound through PipeWire'
  'xdg-desktop-portal: file dialogs'
  'zestbay: tempo, transport and shortcuts shared with ZestBay'
  'zestkeys: instruments'
)
makedepends=('cargo' 'pkgconf')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8688af6209e03c513e8ec7844d7e431a7afb9a20d1020595254f7177e846a43b')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --workspace --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  pkg/stage.sh "$pkgdir/usr" target/release
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 crates/plugin-host/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-plugin-host"
}
