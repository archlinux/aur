pkgname=zestkeys
pkgver=0.1.1
_tag=v0.1.1
pkgrel=1
pkgdesc="Physically modelled piano, organ, guitar, bass, strings, winds, drums, pad, scat singer, synth and SID instruments (CLAP, VST3, standalone)"
arch=('x86_64')
url="https://github.com/lemonxah/zestkeys"
license=('MIT')
groups=('pro-audio')
options=('!lto' '!debug')
depends=(
  'alsa-lib'
  'dbus'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'jack'
  'libglvnd'
  'libx11'
  'libxcb'
  'libxcursor'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'pipewire-jack: connect the standalone programs through PipeWire'
  'xdg-desktop-portal: choose a background image for the stage view'
  'clap-host: host for the CLAP plugins'
  'vst3-host: host for the VST3 plugins'
)
makedepends=('cargo' 'pkgconf')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('e37a83ac45624a795dc643c4b0a55ba9ec077c238e5a4988093168183149143c')

prepare() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --workspace --frozen --release
}

package() {
  cd "$pkgname-${_tag#v}"
  pkg/stage.sh "$pkgdir/usr" target/release
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
