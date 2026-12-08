# Maintainer: Kaarel <github.com/kaareloun>
# Builds latch from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-latch
_app=latch
pkgver=0.3.0
pkgrel=1
pkgdesc="A Wayland lock screen with a blurred wallpaper, a clock and a quote of the day"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libxkbcommon' 'wayland' 'pam' 'fontconfig')
makedepends=('cargo')
conflicts=('latch')
backup=('etc/pam.d/latch')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('d1268b4cc9819b7a1c02e386c7890b0fa8ead767868d898114c706395790a53c')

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
  install -Dm755 target/release/latch "$pkgdir/usr/bin/latch"
  install -Dm644 apps/latch/assets/pam "$pkgdir/etc/pam.d/latch"
  install -Dm644 apps/latch/assets/latch.desktop "$pkgdir/usr/share/applications/latch.desktop"
  install -Dm644 apps/latch/assets/latch.shortcuts "$pkgdir/usr/share/beacon/shortcuts/latch.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/latch/assets/icons/latch-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/latch.png"
  done
  install -Dm644 apps/latch/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/latch.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/latch/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
