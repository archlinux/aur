# Maintainer: Kaarel <github.com/kaareloun>
# Builds tidings from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-tidings
_app=tidings
pkgver=0.4.1
pkgrel=1
pkgdesc="Notifications for Wayland: popups, lasting history, do not disturb and per-app rules, with Rosé Pine themes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'fontconfig')
provides=('notification-daemon')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('0868140a9edcb698b0329dfd2d2f1a72c618a5c7be3e2d9b922fa509658bdf96')

prepare() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p "$_app"
}

check() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen -p "$_app"
}

package() {
  cd "soroi-desktop-$_app-v$pkgver"
  install -Dm755 target/release/tidings "$pkgdir/usr/bin/tidings"
  install -Dm644 apps/tidings/assets/tidings.desktop "$pkgdir/usr/share/applications/tidings.desktop"
  install -Dm644 apps/tidings/assets/tidings.shortcuts "$pkgdir/usr/share/beacon/shortcuts/tidings.shortcuts"
  install -Dm644 apps/tidings/assets/dev.soroi.Tidings.service "$pkgdir/usr/share/dbus-1/services/dev.soroi.Tidings.service"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/tidings/assets/icons/tidings-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/tidings.png"
  done
  install -Dm644 apps/tidings/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/tidings.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/tidings/assets/icons/tidings-256.png "$pkgdir/usr/share/pixmaps/tidings.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/tidings/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
