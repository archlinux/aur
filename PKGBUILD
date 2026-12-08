# Maintainer: Kaarel <github.com/kaareloun>
# Builds dayglass from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-dayglass
_app=dayglass
pkgver=0.2.6
pkgrel=1
pkgdesc="A calendar popover for your bar, with Google Calendar and any iCal feed, in Rosé Pine themes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('55d7f270d210325f581712b605f56f9b13c118df92fdaf582a7d561e43345c93')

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
  install -Dm755 target/release/dayglass "$pkgdir/usr/bin/dayglass"
  install -Dm644 apps/dayglass/assets/dayglass.desktop "$pkgdir/usr/share/applications/dayglass.desktop"
  install -Dm644 apps/dayglass/assets/dayglass.shortcuts "$pkgdir/usr/share/beacon/shortcuts/dayglass.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/dayglass/assets/icons/dayglass-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/dayglass.png"
  done
  install -Dm644 apps/dayglass/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/dayglass.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/dayglass/assets/icons/dayglass-256.png "$pkgdir/usr/share/pixmaps/dayglass.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/dayglass/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
