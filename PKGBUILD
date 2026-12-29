# Maintainer: Kaarel <github.com/kaareloun>
# Builds jukebox from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-jukebox
_app=jukebox
pkgver=0.2.1
pkgrel=1
pkgdesc="A small player for Spotify: search, playlists, mixes that sort your songs, the queue and devices, with Rosé Pine themes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Spotify sign-in in the browser' 'procps-ng: stop the Spotify player that a crash left behind')
makedepends=('cargo')
conflicts=('jukebox')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('9163700ee3184c65ec1849856cf165f08f64b8dcdc87db71b4969902b3f80d2d')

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
  install -Dm755 target/release/jukebox "$pkgdir/usr/bin/jukebox"
  install -Dm644 apps/jukebox/assets/jukebox.desktop "$pkgdir/usr/share/applications/jukebox.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/jukebox/assets/icons/jukebox-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/jukebox.png"
  done
  install -Dm644 apps/jukebox/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/jukebox.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/jukebox/assets/icons/jukebox-256.png "$pkgdir/usr/share/pixmaps/jukebox.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/jukebox/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
