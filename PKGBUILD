# Maintainer: Kaarel <github.com/kaareloun>
# Builds rove from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-rove
_app=rove
pkgver=0.3.0
pkgrel=1
pkgdesc="Chromium browser that blocks ads and cookie banners, and that AI apps can use over MCP"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('cef>=158' 'gcc-libs' 'glibc' 'hicolor-icon-theme')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('7c942dfeceeb4205c761e50453a97d40cac183ab51265bb1bcae3bc32b4a6d15')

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
  export CARGO_TARGET_DIR=target
  cargo test --frozen -p "$_app"
}

package() {
  cd "soroi-desktop-$_app-v$pkgver"
  install -Dm755 target/release/rove "$pkgdir/usr/bin/rove"
  install -Dm644 apps/rove/assets/rove.desktop "$pkgdir/usr/share/applications/rove.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/rove/assets/icons/rove-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/rove.png"
  done
  install -Dm644 apps/rove/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/rove.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/rove/assets/icons/rove-256.png "$pkgdir/usr/share/pixmaps/rove.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/rove/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
