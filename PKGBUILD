# Maintainer: Kaarel <github.com/kaareloun>
# Builds skyline from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-skyline
_app=skyline
pkgver=0.3.2
pkgrel=1
pkgdesc="A status bar for Hyprland: workspaces, tray, network, sound, battery and the next calendar event"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'wayland' 'fontconfig')
optdepends=('hyprland: workspaces and window title' 'wireplumber: volume' 'networkmanager: network name' 'notification-daemon: do not disturb, with Tidings or dunst' 'brightnessctl: backlight scroll' 'pacman-contrib: update count' 'soroi-dayglass: next calendar event')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('80a37b63def0668c5ab88338dc0b47df8c85016c9f014957b2762bce5c06a31e')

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
  install -Dm755 target/release/skyline "$pkgdir/usr/bin/skyline"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/skyline/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
