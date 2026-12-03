# Maintainer: Kaarel <github.com/kaareloun>
# Builds backdrop from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-backdrop
_app=backdrop
pkgver=0.2.0
pkgrel=1
pkgdesc="A wallpaper manager for Wayland that changes the wallpaper with the time of day"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'awww')
optdepends=('xdg-utils: open the wallpaper folder')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('eeeec48c08de9201b5883f2283ac705f864499d9be2cbfe72cdcb8d2e0dfc022')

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
  install -Dm755 target/release/backdrop "$pkgdir/usr/bin/backdrop"
  install -Dm644 apps/backdrop/assets/backdrop.desktop "$pkgdir/usr/share/applications/backdrop.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/backdrop/assets/icons/backdrop-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/backdrop.png"
  done
  install -Dm644 apps/backdrop/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/backdrop.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/backdrop/assets/icons/backdrop-256.png "$pkgdir/usr/share/pixmaps/backdrop.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/backdrop/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
