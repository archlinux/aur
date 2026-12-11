# Maintainer: Kaarel <github.com/kaareloun>
# Builds earshot from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-earshot
_app=earshot
pkgver=0.4.1
pkgrel=1
pkgdesc="A clean volume control for PipeWire and PulseAudio, with Rosé Pine themes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libpulse')
optdepends=('pipewire-pulse: use it with PipeWire')
makedepends=('cargo')
conflicts=('earshot')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('c491a757fe0d6eb4bcef7bf2620218157915e8ca534485c9120fe6d069bd427b')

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
  install -Dm755 target/release/earshot "$pkgdir/usr/bin/earshot"
  install -Dm644 apps/earshot/assets/earshot.desktop "$pkgdir/usr/share/applications/earshot.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/earshot/assets/icons/earshot-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/earshot.png"
  done
  install -Dm644 apps/earshot/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/earshot.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/earshot/assets/icons/earshot-256.png "$pkgdir/usr/share/pixmaps/earshot.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/earshot/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
