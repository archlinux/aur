# Maintainer: Bingusfan360 <bingusfan360@proton.me>
#
# Browser-native Rust/Leptos 0.7 WebAssembly cockpit for MossCraftProtocol
# 10-byte wire-frame telemetry, MOSS project rail, and game-server control
# decks.

pkgname=moss-app
pkgver=0.1.0
pkgrel=1
pkgdesc="MOSS Web Cockpit — Rust/Leptos WebAssembly cockpit for MossCraftProtocol wire telemetry, project rail, and game-server control decks."
arch=('any')
url="https://gitlab.com/Bingusfan360/moss-app"
license=('MIT')
depends=('python' 'hicolor-icon-theme')
makedepends=('cargo' 'rust-wasm' 'trunk' 'wasm-bindgen')
optdepends=(
  'moss-workstation: local MossCraftProtocol QUIC/zstd daemon and native desktop hub'
  'xdg-utils: open the cockpit URL automatically in the default desktop browser'
)
options=('!lto' '!strip' '!debug')
source=("$url/-/archive/v${pkgver}/${pkgname}-v${pkgver}.tar.gz")
sha256sums=('b2bc7886108cd225807cc6ca68cbdc8d55427d35b08e872e222a0ef594704cb3')

build() {
  cd "${pkgname}-v${pkgver}"
  # Clear host-CPU RUSTFLAGS (e.g. -C target-cpu=native from makepkg.conf) so
  # wasm32-unknown-unknown compiles cleanly across Arch/CachyOS workstations.
  unset RUSTFLAGS
  CARGO_TARGET_DIR=target trunk build --release --dist dist
}

check() {
  cd "${pkgname}-v${pkgver}"
  CARGO_TARGET_DIR=target cargo test --locked
}

package() {
  cd "${pkgname}-v${pkgver}"

  install -Dm755 packaging/moss-app-launcher.py "$pkgdir/usr/bin/moss-app"
  install -d "$pkgdir/usr/share/moss-app"
  cp -a dist/. "$pkgdir/usr/share/moss-app/"
  rm -f "$pkgdir/usr/share/moss-app/.trunk-lock"

  install -Dm644 packaging/moss-app.desktop \
    "$pkgdir/usr/share/applications/moss-app.desktop"
  install -Dm644 packaging/moss-app.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/moss-app.svg"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  if [ -f LICENSE ]; then
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
}
