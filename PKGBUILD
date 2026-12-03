# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>

pkgname=gitmun
pkgver=0.15.1
pkgrel=1
_commit=1abbc93
pkgdesc="A cross-platform Git GUI built with Tauri"
arch=(x86_64)
url="https://github.com/cst8t/gitmun"
license=(GPL-3.0-only)
depends=(
  cairo
  desktop-file-utils
  gdk-pixbuf2
  git
  glib2
  gtk-update-icon-cache
  gtk3
  hicolor-icon-theme
  libsoup3
  pango
  webkit2gtk-4.1
  xdg-desktop-portal
  zenity
)
makedepends=(npm cargo-tauri)
options=(!lto)
source=("$pkgname::git+$url#commit=$_commit")
sha256sums=('302bd443ea9755878507f7af5830176c0acd28d3f3e79300560c0752536a832b')

prepare() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_HOME="$srcdir/cargo-home"
    export NPM_HOME="$srcdir/npm-home"
    cd "$pkgname"
    npm install --cache "$srcdir/npm-cache"
    cargo fetch --locked --target host-tuple --manifest-path src-tauri/Cargo.toml
    sed '/Icon/c\Icon=gitmun' packaging/obs/com.cst8t.gitmun.desktop > gitmun.desktop
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export NPM_HOME="$srcdir/npm-home"
    export CARGO_HOME="$srcdir/cargo-home"
    cd "$pkgname"
    npm run generate:icons
    npm run tauri build -- --no-bundle --config "{\"version\":\""$pkgver"\",\"bundle\":{\"active\":true}}"
}

package() {
    cd "$pkgname"
    install -Dm755 src-tauri/target/release/gitmun -t "$pkgdir/usr/bin/"
    install -Dm644 src-tauri/icons/32x32.png "$pkgdir/usr/share/icons/hicolor/32x32/apps/gitmun.png"
    install -Dm644 src-tauri/icons/64x64.png "$pkgdir/usr/share/icons/hicolor/64x64/apps/gitmun.png"
    install -Dm644 src-tauri/icons/128x128.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/gitmun.png"
    install -Dm644 src-tauri/icons/icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/gitmun.png"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 gitmun.desktop -t "$pkgdir/usr/share/applications/"
}
