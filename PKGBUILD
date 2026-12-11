# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-setup from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-setup
_app=soroi-setup
pkgver=0.5.1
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
sha256sums=('038629a393018e4d99100d3e6b15cab37675d37483230116de5820ab795773ad')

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
