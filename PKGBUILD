# Maintainer: Kaarel <github.com/kaareloun>
# Builds twofold from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-twofold
_app=twofold
pkgver=0.3.0
pkgrel=1
_cef=158.0.7-1
pkgdesc="Before and after side by side, for reviewing what an AI agent changed in pages, pictures and games"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
# Rove has the Chromium library that shows the web pages.
depends=('gcc-libs' 'glibc' 'hicolor-icon-theme' 'libglvnd' 'libxkbcommon' 'mesa' 'soroi-rove' 'wayland')
makedepends=('cargo')
options=('!strip')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz"
  "$url/releases/download/rove-cef-$_cef/rove-cef-$_cef-x86_64.tar.xz")
sha256sums=('066caf3a6db7b6c2a72248521b0e38876149dc2cc7ac6bc0b880a3dff5f5580a'
            '6378c4cb778a9af46384bfb98e373c8e3147c4e1789c5ad4d731750fcb917d00')

prepare() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CEF_PATH="$srcdir/rove-cef"
  cargo build --frozen --release -p "$_app"
}

check() {
  cd "soroi-desktop-$_app-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CEF_PATH="$srcdir/rove-cef"
  cargo test --frozen -p "$_app"
}

package() {
  cd "soroi-desktop-$_app-v$pkgver"
  install -Dm755 target/release/twofold "$pkgdir/usr/bin/twofold"
  install -Dm755 target/release/twofold-web "$pkgdir/usr/bin/twofold-web"
  install -Dm644 apps/twofold/assets/twofold.desktop "$pkgdir/usr/share/applications/twofold.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/twofold/assets/icons/twofold-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/twofold.png"
  done
  install -Dm644 apps/twofold/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/twofold.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/twofold/assets/icons/twofold-256.png "$pkgdir/usr/share/pixmaps/twofold.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/twofold/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
