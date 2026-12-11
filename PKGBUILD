# Maintainer: Kaarel <github.com/kaareloun>
# Builds swarm from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-swarm
_app=swarm
pkgver=0.2.0
pkgrel=1
pkgdesc="A torrent client: magnet links, search, and streaming into the video player while it downloads, with Rosé Pine themes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('soroi-matinee: plays streams while they download' 'xdg-utils: open folders and the default player')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('9df6622e4cc7497964fe27dda239876fa7f12add673c96df39f065345f4548c1')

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
  install -Dm755 target/release/swarm "$pkgdir/usr/bin/swarm"
  install -Dm644 apps/swarm/assets/swarm.desktop "$pkgdir/usr/share/applications/swarm.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/swarm/assets/icons/swarm-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/swarm.png"
  done
  install -Dm644 apps/swarm/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/swarm.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/swarm/assets/icons/swarm-256.png "$pkgdir/usr/share/pixmaps/swarm.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/swarm/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
