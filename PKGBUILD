# Maintainer: Kaarel <github.com/kaareloun>
# Builds upkeep from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-upkeep
_app=upkeep
pkgver=0.10.0
pkgrel=1
pkgdesc="See what a pacman and AUR upgrade changes, and what needs your attention, before you run it"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'pacman' 'pacman-contrib' 'curl')
optdepends=('yay: upgrade AUR packages too' 'paru: upgrade AUR packages too')
makedepends=('cargo')
conflicts=('upkeep')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('76d2b2aab6014e62b763e02a8a5ac3d408eb3a5cc75bc8f00a1c53831dc9a820')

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
  install -Dm755 target/release/upkeep "$pkgdir/usr/bin/upkeep"
  install -Dm644 apps/upkeep/assets/upkeep.desktop "$pkgdir/usr/share/applications/upkeep.desktop"
  install -Dm644 apps/upkeep/assets/upkeep.shortcuts "$pkgdir/usr/share/beacon/shortcuts/upkeep.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/upkeep/assets/icons/upkeep-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/upkeep.png"
  done
  install -Dm644 apps/upkeep/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/upkeep.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/upkeep/assets/icons/upkeep-256.png "$pkgdir/usr/share/pixmaps/upkeep.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/upkeep/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
