# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-split from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-split
_app=soroi-split
pkgver=0.1.0
pkgrel=1
pkgdesc="Split: shared expenses and balances from Soroi Split, offline too"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Soroi sign-in in the browser'
            'zenity: save the CSV export')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('7ae74cad0261e4e5cfd11d77888130b636bef310cfee0a0611c147a67065d44d')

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
  install -Dm755 target/release/soroi-split "$pkgdir/usr/bin/soroi-split"
  install -Dm644 apps/soroi-split/assets/soroi-split.desktop "$pkgdir/usr/share/applications/soroi-split.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/soroi-split/assets/icons/soroi-split-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-split.png"
  done
  install -Dm644 apps/soroi-split/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-split.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/soroi-split/assets/icons/soroi-split-256.png "$pkgdir/usr/share/pixmaps/soroi-split.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/soroi-split/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
