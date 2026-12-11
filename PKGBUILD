# Maintainer: Kaarel <github.com/kaareloun>
# Builds standby from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-standby
_app=standby
pkgver=0.4.1
pkgrel=1
pkgdesc="Power and idle settings for Hyprland laptops: power profiles, charge limit, idle timers and lid"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'hyprland' 'hypridle' 'tlp' 'polkit')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('df17887db9309b3fd01b0f0552798fcb07047e6f4efb19713b17a2a89aa27ef2')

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
  install -Dm755 target/release/standby "$pkgdir/usr/bin/standby"
  install -Dm644 apps/standby/assets/standby.desktop "$pkgdir/usr/share/applications/standby.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/standby/assets/icons/standby-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/standby.png"
  done
  install -Dm644 apps/standby/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/standby.svg"
  # Lets pkexec remember the password for a few minutes.
  install -Dm644 apps/standby/assets/dev.soroi.standby.policy "$pkgdir/usr/share/polkit-1/actions/dev.soroi.standby.policy"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/standby/assets/icons/standby-256.png "$pkgdir/usr/share/pixmaps/standby.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/standby/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
