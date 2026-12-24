# Maintainer: Renan Biegelmeyer <renan.biegel@gmail.com>
pkgname=pacman-notifier
pkgver=0.3.0
pkgrel=2
pkgdesc="Pacman update notifier for the system tray (StatusNotifierItem)"
arch=('x86_64' 'aarch64')
url="https://github.com/renanbs/pacman-notifier"
license=('MIT')
depends=('gcc-libs')
makedepends=('rustup')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('d1cf7f4ae82921eb9d47bdb8eedf8dba9db2a86d6dc89f00254c97b65f404fba')

prepare() {
  cd "$pkgname-$pkgver"
  rustup toolchain install 1.99.1 --profile minimal --component cargo 2>/dev/null || true
  rustup run 1.99.1 cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgname-$pkgver"
  rustup run 1.99.1 cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  rustup run 1.99.1 cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "assets/$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"

  local size
  for size in 16 22 24 32 48 256; do
    install -Dm644 "assets/hicolor/${size}x${size}/apps/$pkgname.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/$pkgname.png"
  done
}
