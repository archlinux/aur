# Maintainer: Kaarel <github.com/kaareloun>
# Builds viewfinder from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-viewfinder
_app=viewfinder
pkgver=0.5.2
pkgrel=1
pkgdesc="Screenshots and screen recordings for Hyprland: select an area, mark it up or trim the video"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'grim' 'wf-recorder' 'ffmpeg' 'wl-clipboard' 'libnotify')
optdepends=('hyprland: window rules, window picking and the fullscreen overlay')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('06e7ead4b7ea82ffdd0a7ebbee9e02cdff2a8f4678f3d83079f7f070a4b7a213')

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
  install -Dm755 target/release/viewfinder "$pkgdir/usr/bin/viewfinder"
  install -Dm644 apps/viewfinder/assets/viewfinder.desktop "$pkgdir/usr/share/applications/viewfinder.desktop"
  install -Dm644 apps/viewfinder/assets/viewfinder.shortcuts "$pkgdir/usr/share/beacon/shortcuts/viewfinder.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/viewfinder/assets/icons/viewfinder-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/viewfinder.png"
  done
  install -Dm644 apps/viewfinder/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/viewfinder.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/viewfinder/assets/icons/viewfinder-256.png "$pkgdir/usr/share/pixmaps/viewfinder.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/viewfinder/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
