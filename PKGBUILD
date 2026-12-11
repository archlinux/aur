# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-notes from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-notes
_app=soroi-notes
pkgver=0.5.1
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
sha256sums=('392b64d7d56543b240e02e69cb69b19c8628f5d8dcb1bf388b6469e2a4a0a5d6')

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
  install -Dm644 apps/soroi-notes/assets/soroi-notes.shortcuts "$pkgdir/usr/share/beacon/shortcuts/soroi-notes.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/soroi-notes/assets/icons/soroi-notes-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-notes.png"
  done
  install -Dm644 apps/soroi-notes/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-notes.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/soroi-notes/assets/icons/soroi-notes-256.png "$pkgdir/usr/share/pixmaps/soroi-notes.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/soroi-notes/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
