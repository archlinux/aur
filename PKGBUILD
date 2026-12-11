# Maintainer: Kaarel <github.com/kaareloun>
# Builds headroom from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-headroom
_app=headroom
pkgver=0.5.1
pkgrel=1
pkgdesc="See what fills your disks: a sunburst of folders and files, like Filelight"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('glib2: move files to the trash' 'xdg-utils: open folders in the file manager')
makedepends=('cargo')
conflicts=('headroom')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('9084b7e0c985b59dd391c1cbfe91800c0bbfe31a32eeed9e820dc382e94fde4a')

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
  install -Dm755 target/release/headroom "$pkgdir/usr/bin/headroom"
  install -Dm644 apps/headroom/assets/headroom.desktop "$pkgdir/usr/share/applications/headroom.desktop"
  install -Dm644 apps/headroom/assets/headroom.shortcuts "$pkgdir/usr/share/beacon/shortcuts/headroom.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/headroom/assets/icons/headroom-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/headroom.png"
  done
  install -Dm644 apps/headroom/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/headroom.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/headroom/assets/icons/headroom-256.png "$pkgdir/usr/share/pixmaps/headroom.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/headroom/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
