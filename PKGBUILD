# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-posts from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-posts
_app=soroi-posts
pkgver=0.1.0
pkgrel=1
pkgdesc="Posts: answer threads from the accounts of your brands, and send each reply with Enter"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'soroi-rove')
optdepends=('xdg-utils: open the Soroi sign-in in the browser' 'libnotify: notices when something waits for you')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('9dd5005bacabf8ae6ef965cfabad67a6306040a38f1119bd74bfc4dbff604123')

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
  install -Dm755 target/release/soroi-posts "$pkgdir/usr/bin/soroi-posts"
  install -Dm644 apps/soroi-posts/assets/soroi-posts.desktop "$pkgdir/usr/share/applications/soroi-posts.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/soroi-posts/assets/icons/soroi-posts-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-posts.png"
  done
  install -Dm644 apps/soroi-posts/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-posts.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/soroi-posts/assets/icons/soroi-posts-256.png "$pkgdir/usr/share/pixmaps/soroi-posts.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/soroi-posts/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
