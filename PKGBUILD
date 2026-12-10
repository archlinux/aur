# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-photos from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-photos
_app=soroi-photos
pkgver=0.2.0
pkgrel=1
pkgdesc="Photos: backs up photo folders on this computer to Soroi Photos, from the tray or menu bar"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Soroi sign-in in the browser' 'zenity: pick folders in a dialog')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('1dd50916836ee52171fdd226f3e66c46e824a3568e496ce99259ad7fb48b42d4')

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
  install -Dm755 target/release/soroi-photos "$pkgdir/usr/bin/soroi-photos"
  install -Dm644 apps/soroi-photos/assets/soroi-photos.desktop "$pkgdir/usr/share/applications/soroi-photos.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/soroi-photos/assets/icons/soroi-photos-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-photos.png"
  done
  install -Dm644 apps/soroi-photos/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-photos.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/soroi-photos/assets/icons/soroi-photos-256.png "$pkgdir/usr/share/pixmaps/soroi-photos.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/soroi-photos/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
