# Maintainer: agzes <agzes0@proton.me>
pkgname=fluautoclicker
pkgver=0.1.0.beta.10
pkgrel=1
_upstream=0.1.0-beta.10
pkgdesc="Cross-platform automation tool for mouse clicks, keyboard input and macros"
arch=('x86_64')
url="https://github.com/Agzes/FluAutoClicker"
license=('GPL-3.0-or-later')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'librsvg' 'gdk-pixbuf2' 'hicolor-icon-theme' 'xdg-utils' 'xdotool')
makedepends=('cargo' 'nodejs' 'pnpm' 'pkgconf')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v.$_upstream.tar.gz"
        'fluautoclicker.desktop')
sha256sums=('09d615790ca9f77f8c27536958354909fa67b3b4873e1a310732a986f97a74bc'
            '9060aebc80c5ff5c27a55a67a5ff5c848257861f0c9b0c2c466aeef355c83c91')

prepare() {
  cd "FluAutoClicker-v.$_upstream"
  export RUSTUP_TOOLCHAIN=stable
  printf 'allowBuilds:\n  esbuild: true\n' > pnpm-workspace.yaml
  pnpm install --frozen-lockfile
  cargo fetch --locked --manifest-path src-tauri/Cargo.toml
}

build() {
  cd "FluAutoClicker-v.$_upstream"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  pnpm tauri build --no-bundle --features beta-devtools
}

package() {
  cd "FluAutoClicker-v.$_upstream"
  install -Dm755 src-tauri/target/release/fluautoclicker "$pkgdir/usr/bin/fluautoclicker"
  install -Dm644 src-tauri/icons/32x32.png "$pkgdir/usr/share/icons/hicolor/32x32/apps/fluautoclicker.png"
  install -Dm644 src-tauri/icons/64x64.png "$pkgdir/usr/share/icons/hicolor/64x64/apps/fluautoclicker.png"
  install -Dm644 src-tauri/icons/128x128.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/fluautoclicker.png"
  install -Dm644 "$srcdir/fluautoclicker.desktop" "$pkgdir/usr/share/applications/fluautoclicker.desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
