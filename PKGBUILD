# Maintainer: Kaarel <github.com/kaareloun>
# Builds latch from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-latch
_app=latch
pkgver=0.4.1
pkgrel=1
pkgdesc="A Wayland lock screen with a blurred wallpaper, a clock and a quote of the day"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libxkbcommon' 'wayland' 'pam' 'fontconfig')
optdepends=('polkit: password window for apps that need admin rights')
makedepends=('cargo')
conflicts=('latch')
backup=('etc/pam.d/latch')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('511a3804a9596840caca8f8bd4bd0c24e5186c580fc2c76c391251f2f6b6bfe2')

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
  install -Dm755 target/release/latch-agent "$pkgdir/usr/bin/latch-agent"
  install -Dm644 apps/latch/assets/pam "$pkgdir/etc/pam.d/latch"
  install -Dm644 apps/latch/assets/latch.desktop "$pkgdir/usr/share/applications/latch.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/latch/assets/icons/latch-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/latch.png"
  done
  install -Dm644 apps/latch/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/latch.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/latch/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
