# Maintainer: crl <crl18039102576@126.com>

pkgname=agent-kwin
pkgver=1.1.0
pkgrel=1
pkgdesc="MCP server and CLI for Linux desktop GUI automation on KDE Plasma 6 Wayland"
arch=('x86_64' 'aarch64')
url="https://github.com/isac322/agent-kwin"
license=('MIT')
depends=(
  'at-spi2-core'
  'dbus'
  'glibc'
  'kwin'
  'libgcc'
  'libxkbcommon'
  'qt6-wayland'
)
makedepends=('cargo')
optdepends=(
  'pipewire: private sound server and screencasts in virtual sessions'
  'pipewire-alsa: ALSA sound isolation in virtual sessions'
  'pipewire-pulse: PulseAudio sound isolation in virtual sessions'
  'spectacle: screenshot fallback when KWin ScreenShot2 interface is unavailable'
  'wireplumber: private sound server and screencasts in virtual sessions'
)
provides=('kwin-mcp')
conflicts=('kwin-mcp')
replaces=('kwin-mcp')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('0f5823a352dc636b6e4c0ad7468fbf3039fd17e31a57629523afa8a6bcd4a6aa')

prepare() {
  cd "$pkgname-$pkgver/crates/$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver/crates/$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --features kwin-mcp-package
}

check() {
  cd "$pkgname-$pkgver/crates/$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --features kwin-mcp-package
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "crates/$pkgname/target/release/agent-kwin" -t "$pkgdir/usr/bin/"
  install -Dm755 "crates/$pkgname/target/release/kwin-mcp" -t "$pkgdir/usr/bin/"
  install -Dm755 "crates/$pkgname/target/release/kwin-mcp-cli" -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 THIRD-PARTY-LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
}
