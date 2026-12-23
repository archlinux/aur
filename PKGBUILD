# Maintainer: Kaarel <github.com/kaareloun>
# Builds uplink from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-uplink
_app=uplink
pkgver=0.7.0
pkgrel=1
pkgdesc="A clean network manager: Wi-Fi, wired and VPN connections on one screen, with Rosé Pine themes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'networkmanager')
makedepends=('cargo')
conflicts=('uplink')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('ee88cf0ef153dce046c3aa66783034589d4a25fa807c6417d440fe779940bd2e')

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
  install -Dm755 target/release/uplink "$pkgdir/usr/bin/uplink"
  install -Dm644 apps/uplink/assets/uplink.desktop "$pkgdir/usr/share/applications/uplink.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/uplink/assets/icons/uplink-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/uplink.png"
  done
  install -Dm644 apps/uplink/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/uplink.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/uplink/assets/icons/uplink-256.png "$pkgdir/usr/share/pixmaps/uplink.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/uplink/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
