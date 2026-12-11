# Maintainer: Kaarel <github.com/kaareloun>
# Builds tailor from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-tailor
_app=tailor
pkgver=0.5.2
pkgrel=1
pkgdesc="Settings and appearance hub for Hyprland: themes, fonts, cursor, keyboard, touchpad, brightness, night light and default apps"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'hyprland' 'fontconfig' 'brightnessctl' 'xdg-utils')
optdepends=('hyprsunset: night light' 'qt6ct: Qt apps follow the Qt settings' 'kvantum: Kvantum themes for Qt apps' 'ddcutil: brightness of external screens')
makedepends=('cargo')
conflicts=('tailor')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('38c2a392c0402c6187d0e5e7d6c0db8627b5c5620394d4247234f9de3c62f663')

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
  install -Dm755 target/release/tailor "$pkgdir/usr/bin/tailor"
  install -Dm644 apps/tailor/assets/tailor.desktop "$pkgdir/usr/share/applications/tailor.desktop"
  install -Dm644 apps/tailor/assets/tailor.shortcuts "$pkgdir/usr/share/beacon/shortcuts/tailor.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/tailor/assets/icons/tailor-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/tailor.png"
  done
  install -Dm644 apps/tailor/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/tailor.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/tailor/assets/icons/tailor-256.png "$pkgdir/usr/share/pixmaps/tailor.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/tailor/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
