# Maintainer: Kaarel <github.com/kaareloun>
# Builds pinhole from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-pinhole
_app=pinhole
pkgver=0.5.0
pkgrel=1
pkgdesc="A fast image viewer: zoom, filmstrip, photo details and slideshows"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('wl-clipboard: copy images' 'glib2: move images to the trash' 'xdg-utils: show the folder and open map links')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('7336668e15340e6cb08dd8a204015ae0b3b6c08b8426504d3c91cbfaee54892c')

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
  install -Dm755 target/release/pinhole "$pkgdir/usr/bin/pinhole"
  install -Dm644 apps/pinhole/assets/pinhole.desktop "$pkgdir/usr/share/applications/pinhole.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/pinhole/assets/icons/pinhole-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/pinhole.png"
  done
  install -Dm644 apps/pinhole/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/pinhole.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/pinhole/assets/icons/pinhole-256.png "$pkgdir/usr/share/pixmaps/pinhole.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/pinhole/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
