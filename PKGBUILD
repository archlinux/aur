# Maintainer: Kaarel <github.com/kaareloun>
# Builds lineup from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-lineup
_app=lineup
pkgver=0.4.1
pkgrel=1
pkgdesc="A clean display manager for Linux and macOS: arrange screens, set modes and see what is plugged in"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('ddcutil: brightness of external screens' 'kscreen: KDE Plasma' 'wlr-randr: labwc, Wayfire, river and other wlroots desktops' 'xorg-xrandr: X11 desktops')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('511020978d5ef1384cd267a3dca312ae77f060785a11509d27ca3dc455d8c456')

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
  install -Dm755 target/release/lineup "$pkgdir/usr/bin/lineup"
  install -Dm644 apps/lineup/assets/lineup.desktop "$pkgdir/usr/share/applications/lineup.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/lineup/assets/icons/lineup-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/lineup.png"
  done
  install -Dm644 apps/lineup/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/lineup.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/lineup/assets/icons/lineup-256.png "$pkgdir/usr/share/pixmaps/lineup.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/lineup/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
