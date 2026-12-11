# Maintainer: Kaarel <github.com/kaareloun>
# Builds tether from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-tether
_app=tether
pkgver=0.1.0
pkgrel=1
pkgdesc="A fast GPU terminal: tabs, splits, Kitty keyboard and graphics, kitty.conf import"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'vulkan-icd-loader')
optdepends=('kitty-terminfo: TERM=xterm-kitty, so programs know every Kitty feature' 'xdg-utils: open links and files' 'less: open the last output in a pager')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('fe2d137854009d118b2b1eacd3d1ba59c5b0a75b68eb54b7ebe0346b549a6cfa')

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
  install -Dm755 target/release/tether "$pkgdir/usr/bin/tether"
  install -Dm644 apps/tether/assets/tether.desktop "$pkgdir/usr/share/applications/tether.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/tether/assets/icons/tether-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/tether.png"
  done
  install -Dm644 apps/tether/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/tether.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/tether/assets/icons/tether-256.png "$pkgdir/usr/share/pixmaps/tether.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/tether/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
