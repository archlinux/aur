# Maintainer: Kaarel <github.com/kaareloun>
# Builds mailroom from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-mailroom
_app=mailroom
pkgver=0.4.1
pkgrel=1
pkgdesc="Catches the mail your local apps send over SMTP, like Mailpit, so you can read it instead of sending it, with Rosé Pine themes"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'fontconfig')
optdepends=('xdg-utils: open mail and attachments in the browser')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('76e8afe61fa0ff2ca76e68b45cb5c2ea29174494a9cf12717bced9723e82643c')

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
  install -Dm755 target/release/mailroom "$pkgdir/usr/bin/mailroom"
  install -Dm644 apps/mailroom/assets/mailroom.desktop "$pkgdir/usr/share/applications/mailroom.desktop"
  install -Dm644 apps/mailroom/assets/mailroom.shortcuts "$pkgdir/usr/share/beacon/shortcuts/mailroom.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/mailroom/assets/icons/mailroom-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/mailroom.png"
  done
  install -Dm644 apps/mailroom/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/mailroom.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/mailroom/assets/icons/mailroom-256.png "$pkgdir/usr/share/pixmaps/mailroom.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/mailroom/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
