# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-setup from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-setup
_app=soroi-setup
pkgver=0.6.0
pkgrel=1
pkgdesc="First-run setup for Soroi Desktop: installs the apps, writes the Hyprland autostart and binds, and sets one theme"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc')
optdepends=('paru: install the apps from the AUR'
            'yay: install the apps from the AUR'
            'hyprland: autostart, binds and window rules')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('32781270c06823f6454c39761473d074bee81f04ec91e255faf4c14e0d94ee9e')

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
  install -Dm755 target/release/soroi-setup "$pkgdir/usr/bin/soroi-setup"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/soroi-setup/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
