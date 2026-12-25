# Maintainer: Kaarel <github.com/kaareloun>
# Builds beacon from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-beacon
_app=beacon
pkgver=0.8.1
pkgrel=1
pkgdesc="A fast keyboard launcher: apps, calculator, system commands and Claude, with Rosé Pine themes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('claude-code: ask Claude from the launcher' 'wl-clipboard: copy results and clipboard history' 'noto-fonts-emoji: emoji picker' 'xdotool: paste emojis on X11')
makedepends=('cargo')
conflicts=('beacon')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('7d65c6edf54c31878864465bc5de2063d1c108e1760dda13c9efe99249edba91')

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
  install -Dm755 target/release/beacon "$pkgdir/usr/bin/beacon"
  install -Dm644 apps/beacon/assets/beacon.desktop "$pkgdir/usr/share/applications/beacon.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/beacon/assets/icons/beacon-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/beacon.png"
  done
  install -Dm644 apps/beacon/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/beacon.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/beacon/assets/icons/beacon-256.png "$pkgdir/usr/share/pixmaps/beacon.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/beacon/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
