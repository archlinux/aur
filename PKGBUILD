# Maintainer: Kaarel <github.com/kaareloun>
# Builds gangway from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-gangway
_app=gangway
pkgver=0.1.2
pkgrel=1
pkgdesc="Your SSH hosts in one window: find one, see if it answers, and connect, with a built-in SSH client and Rosé Pine themes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('openssh: connect with ssh instead of the built-in client' 'tailscale: list Tailscale peers' 'avahi: list SSH servers on the local network')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('5e38d68317c389e687cc04dd49525a6ca91c0c57c385e289970b7c165ff3a24f')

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
  install -Dm755 target/release/gangway "$pkgdir/usr/bin/gangway"
  install -Dm644 apps/gangway/assets/gangway.desktop "$pkgdir/usr/share/applications/gangway.desktop"
  install -Dm644 apps/gangway/assets/gangway.shortcuts "$pkgdir/usr/share/beacon/shortcuts/gangway.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/gangway/assets/icons/gangway-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/gangway.png"
  done
  install -Dm644 apps/gangway/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/gangway.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/gangway/assets/icons/gangway-256.png "$pkgdir/usr/share/pixmaps/gangway.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/gangway/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
