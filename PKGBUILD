# Maintainer: Kaarel <github.com/kaareloun>
# Builds moorings from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-moorings
_app=moorings
pkgver=0.4.1
pkgrel=1
pkgdesc="Every dev server that runs on this computer: project, port, page title and state, with Rosé Pine themes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('docker: published ports of containers' 'xdg-utils: open pages and folders')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('dde0f2fc266e902cb637142b0ce636ec414f53ea837cc4904a05baabaf959734')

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
  install -Dm755 target/release/moorings "$pkgdir/usr/bin/moorings"
  install -Dm644 apps/moorings/assets/moorings.desktop "$pkgdir/usr/share/applications/moorings.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/moorings/assets/icons/moorings-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/moorings.png"
  done
  install -Dm644 apps/moorings/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/moorings.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/moorings/assets/icons/moorings-256.png "$pkgdir/usr/share/pixmaps/moorings.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/moorings/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
