# Maintainer: Kaarel <github.com/kaareloun>
# Builds lookout from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-lookout
_app=lookout
pkgver=0.5.1
pkgrel=1
pkgdesc="A fast, good-looking system monitor with Rosé Pine themes, an htop replacement with a GUI"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
makedepends=('cargo')
conflicts=('lookout')
replaces=('lookout')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('980a1b12cb176bd5701434dc9591ed976e5d8e1a81e8185d8e79d088c807a552')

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
  install -Dm755 target/release/lookout "$pkgdir/usr/bin/lookout"
  install -Dm644 apps/lookout/assets/lookout.desktop "$pkgdir/usr/share/applications/lookout.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/lookout/assets/icons/lookout-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/lookout.png"
  done
  install -Dm644 apps/lookout/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/lookout.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/lookout/assets/icons/lookout-256.png "$pkgdir/usr/share/pixmaps/lookout.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/lookout/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
