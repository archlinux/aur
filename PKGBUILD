# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-notes from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-notes
_app=soroi-notes
pkgver=0.8.1
pkgrel=1
pkgdesc="Notes: pages, links, tasks and images saved on this computer, with optional Soroi sync"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open links and the Soroi sign-in in the browser'
            'zenity: pick images with the image button'
            'soroi-dayglass: show dated pages in the calendar and send reminders')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('c0523c53b3c0edcc9fe0fa108b39690c69cf49dd55a614bd81dc794982af3fda')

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
  install -Dm755 target/release/soroi-notes "$pkgdir/usr/bin/soroi-notes"
  install -Dm644 apps/soroi-notes/assets/soroi-notes.desktop "$pkgdir/usr/share/applications/soroi-notes.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/soroi-notes/assets/icons/soroi-notes-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-notes.png"
  done
  install -Dm644 apps/soroi-notes/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-notes.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/soroi-notes/assets/icons/soroi-notes-256.png "$pkgdir/usr/share/pixmaps/soroi-notes.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/soroi-notes/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
