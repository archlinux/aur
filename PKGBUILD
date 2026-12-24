# Maintainer: Kaarel <github.com/kaareloun>
# Builds bough from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-bough
_app=bough
pkgver=0.3.0
pkgrel=1
pkgdesc="A git graph: branches, commits with their diffs, staging and the everyday git actions, with Rosé Pine themes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'git' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('zenity: pick a folder with a dialog')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('b3f1f8fd29b5632420adf0bfa2eaf3e439d3a387445942b36ac8e44297530206')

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
  install -Dm755 target/release/bough "$pkgdir/usr/bin/bough"
  install -Dm644 apps/bough/assets/bough.desktop "$pkgdir/usr/share/applications/bough.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/bough/assets/icons/bough-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/bough.png"
  done
  install -Dm644 apps/bough/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/bough.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/bough/assets/icons/bough-256.png "$pkgdir/usr/share/pixmaps/bough.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/bough/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
