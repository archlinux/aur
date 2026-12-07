# Maintainer: florexdev <https://github.com/florexdev>
pkgname=lemmit
pkgver=1.0.0
pkgrel=1
pkgdesc="Reddit-style desktop client for lemmy.world (Tauri)"
arch=('x86_64' 'aarch64')
url="https://github.com/florexdev/lemmit"
license=('MIT')
depends=('webkit2gtk-4.1' 'gtk3')
makedepends=('cargo' 'cargo-tauri')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('da1dfb3c180a2cb565ebab7774f45f3925dd3b943e6fccdc75a1bad6860e2a30')

prepare() {
  cd "$pkgname-$pkgver/src-tauri"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo tauri build --no-bundle
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/lemmit "$pkgdir/usr/bin/lemmit"
  install -Dm644 lemmit.desktop "$pkgdir/usr/share/applications/lemmit.desktop"
  install -Dm644 src-tauri/icons/icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/lemmit.png"
  install -Dm644 src-tauri/icons/128x128.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/lemmit.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
