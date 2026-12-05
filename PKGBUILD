# Maintainer: Kaarel <github.com/kaareloun>
# Builds dayglass from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-dayglass
_app=dayglass
pkgver=0.1.2
pkgrel=1
pkgdesc="A calendar popover for your bar, with Google Calendar and any iCal feed, in Rosé Pine themes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('8fdfdd072d196c082dfae0f57558fcff0286340ce97afb6eb34ed953f73836e2')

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
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/dayglass/assets/icons/dayglass-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/dayglass.png"
  done
  install -Dm644 apps/dayglass/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/dayglass.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/dayglass/assets/icons/dayglass-256.png "$pkgdir/usr/share/pixmaps/dayglass.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/dayglass/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
