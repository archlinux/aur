# Maintainer: Eray AYDIN <https://era.yayd.in>

pkgname=homekeeper
pkgver=0.2.0
pkgrel=1
pkgdesc="Catches the litterbugs dumping junk in your home folder"
arch=('x86_64' 'aarch64')
url="https://github.com/erayaydin/homekeeper"
license=('MIT')
depends=(
  'cairo'
  'dbus'
  'gcc-libs'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'libappindicator-gtk3'
  'libsoup3'
  'webkit2gtk-4.1'
)
makedepends=('cargo' 'nodejs' 'pnpm' 'librsvg')
conflicts=('homekeeper-bin')
# ring, which the updater uses, fails to link when its C code is built with
# GCC's -flto.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('0749e63d56aa3fd448b051bb5930d2850c68ec5076c6b3b78e816a606bc16553')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
  pnpm --dir ui install --frozen-lockfile --store-dir "$srcdir/pnpm-store"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR="$PWD/target"
  export TAURI_APP_PATH="$PWD/crates/app"
  cargo build --frozen --release -p homekeeper-cli
  pnpm --dir ui tauri build --bundles deb -- --frozen
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR="$PWD/target"
  cargo test --frozen --release -p homekeeper-core -p homekeeper-cli
}

package() {
  cd "$pkgname-$pkgver"
  local deb
  deb=$(find target/release/bundle/deb -name '*.deb' -print -quit)
  bsdtar -xOf "$deb" 'data.tar.*' | bsdtar -xf - -C "$pkgdir"
  install -Dm755 target/release/homekeeper -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
