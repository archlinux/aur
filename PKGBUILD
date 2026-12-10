# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-sheets from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-sheets
_app=soroi-sheets
pkgver=0.5.1
pkgrel=1
pkgdesc="Sheets: spreadsheets with formulas and tabs on this computer, with optional Soroi sync"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Soroi sign-in in the browser'
            'zenity: open and save CSV files')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('22a28a50909ef87252f2f7aa117b65e7c2f4e7f02d8124c9d31fcd5ec2c4e3f2')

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
  install -Dm755 target/release/soroi-sheets "$pkgdir/usr/bin/soroi-sheets"
  install -Dm644 apps/soroi-sheets/assets/soroi-sheets.desktop "$pkgdir/usr/share/applications/soroi-sheets.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/soroi-sheets/assets/icons/soroi-sheets-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-sheets.png"
  done
  install -Dm644 apps/soroi-sheets/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-sheets.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/soroi-sheets/assets/icons/soroi-sheets-256.png "$pkgdir/usr/share/pixmaps/soroi-sheets.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/soroi-sheets/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
