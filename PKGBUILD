pkgname=augenblick
pkgver=0.7.0
pkgrel=1
pkgdesc="Fullscreen eye-blink overlay for X11 and Wayland"
arch=('x86_64' 'aarch64')
url="https://github.com/x71c9/augenblick"
license=('MIT')
depends=('glibc')
makedepends=('rust')

source=("$pkgname-$pkgver.tar.gz::https://codeload.github.com/x71c9/$pkgname/tar.gz/refs/tags/v$pkgver")
sha256sums=("493fb5791a4259ab59fe58975e0c076907116a279c400e6f30b381c01fdd6fea")

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/augenblick"
  install -Dm644 "contrib/augenblick.service" "$pkgdir/usr/lib/systemd/user/augenblick.service"
}
