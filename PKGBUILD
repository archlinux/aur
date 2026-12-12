# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-secrets from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-secrets
_app=soroi-secrets
pkgver=0.4.0
pkgrel=1
pkgdesc="Secrets: end-to-end encrypted password manager with fill on request and secret:// for commands"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdotool: type into X11 windows')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('9ee0e99d8ebda4c0afaa34bc5eb95f77b3cbf9a44fced7e52d4b38cde41bae98')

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
  install -Dm755 target/release/soroi-secrets "$pkgdir/usr/bin/soroi-secrets"
  install -Dm644 apps/soroi-secrets/assets/soroi-secrets.desktop "$pkgdir/usr/share/applications/soroi-secrets.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/soroi-secrets/assets/icons/soroi-secrets-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-secrets.png"
  done
  install -Dm644 apps/soroi-secrets/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-secrets.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/soroi-secrets/assets/icons/soroi-secrets-256.png "$pkgdir/usr/share/pixmaps/soroi-secrets.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/soroi-secrets/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  apps/soroi-secrets/extension/build.sh >/dev/null
  install -dm755 "$pkgdir/usr/share/soroi-secrets"
  cp -r apps/soroi-secrets/extension/dist "$pkgdir/usr/share/soroi-secrets/extension"
}
