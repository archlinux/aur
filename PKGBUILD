# Maintainer: Akrm Al-Hakimi <akrm@cachebag.sh>
pkgname=nmrs
pkgver=2.3.0
pkgrel=1
pkgdesc="NetworkManager client built on nmrs and gpui"
arch=('x86_64')
url="https://github.com/freedesktop-rs/nmrs-gui"
license=('MIT')
depends=('networkmanager' 'fontconfig' 'freetype2' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'vulkan-icd-loader')
makedepends=('cargo')
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a2a4f1bb4436c90a03f8ec34c1b18b02aea1e097f30a00cb20a727ee76cb3476')

prepare() {
  cd "nmrs-gui-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "nmrs-gui-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "nmrs-gui-$pkgver"
  install -Dm755 target/release/nmrs-gui "$pkgdir/usr/bin/nmrs-gui"
  ln -s nmrs-gui "$pkgdir/usr/bin/nmrs"
  install -Dm644 nmrs.desktop "$pkgdir/usr/share/applications/nmrs.desktop"
  install -Dm644 nmrs-tray.service "$pkgdir/usr/lib/systemd/user/nmrs-tray.service"
  install -Dm644 assets/nmrs.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/nmrs.svg"
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
