# Maintainer: Kaarel <github.com/kaareloun>
# Builds soroi-chat from the Soroi Desktop monorepo. Updated by .github/workflows/release.yml.
pkgname=soroi-chat
_app=soroi-chat
pkgver=0.1.0
pkgrel=1
pkgdesc="Chat: channels and direct messages of your Soroi workspace, live in a native window"
arch=('x86_64' 'aarch64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open links, files and the Soroi sign-in'
            'zenity: pick files with the attach button')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_app-v$pkgver.tar.gz")
sha256sums=('b499e6ac39b587064ffd34691ad3d8993b33e564d9ace52852394717d39fbe28')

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
  install -Dm755 target/release/soroi-chat "$pkgdir/usr/bin/soroi-chat"
  install -Dm644 apps/soroi-chat/assets/soroi-chat.desktop "$pkgdir/usr/share/applications/soroi-chat.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "apps/soroi-chat/assets/icons/soroi-chat-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-chat.png"
  done
  install -Dm644 apps/soroi-chat/assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-chat.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 apps/soroi-chat/assets/icons/soroi-chat-256.png "$pkgdir/usr/share/pixmaps/soroi-chat.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 apps/soroi-chat/README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
