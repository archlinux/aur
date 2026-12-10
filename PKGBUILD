# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-time from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-time
_app=soroi-time
pkgver=0.6.0
pkgrel=1
pkgdesc="Time: a timer for your hours in the tray or menu bar, saved on this computer, with optional Soroi Time sync"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Soroi sign-in in the browser')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('e3dc9550df9d6b87a048e3495941aacc6f1b6be930fb1f8ace359a32e83c9bb0')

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
  install -Dm755 target/release/soroi-time "$pkgdir/usr/bin/soroi-time"
  install -Dm644 apps/soroi-time/assets/soroi-time.desktop "$pkgdir/usr/share/applications/soroi-time.desktop"
  install -Dm644 apps/soroi-time/assets/soroi-time.shortcuts "$pkgdir/usr/share/beacon/shortcuts/soroi-time.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/soroi-time/assets/icons/soroi-time-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-time.png"
  done
  install -Dm644 apps/soroi-time/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-time.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/soroi-time/assets/icons/soroi-time-256.png "$pkgdir/usr/share/pixmaps/soroi-time.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/soroi-time/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
