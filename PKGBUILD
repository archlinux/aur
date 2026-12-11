# Maintainer: Kaarel <github.com/kaareloun>
# Builds manifest from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-manifest
_app=manifest
pkgver=0.4.1
pkgrel=1
pkgdesc="A clean device manager: every piece of hardware, its driver and live state, with Rosé Pine themes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'hwdata' 'udisks2')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('93c449c78158466e44b65802f90abd2a8bb61bfef3535f628f4ed18f8e79e8ee')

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
  install -Dm755 target/release/manifest "$pkgdir/usr/bin/manifest"
  install -Dm644 apps/manifest/assets/manifest.desktop "$pkgdir/usr/share/applications/manifest.desktop"
  install -Dm644 apps/manifest/assets/manifest.shortcuts "$pkgdir/usr/share/beacon/shortcuts/manifest.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/manifest/assets/icons/manifest-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/manifest.png"
  done
  install -Dm644 apps/manifest/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/manifest.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/manifest/assets/icons/manifest-256.png "$pkgdir/usr/share/pixmaps/manifest.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/manifest/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
