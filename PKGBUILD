# Maintainer: kuznix-code <https://github.com/kuznix-code>
pkgname=aerode-cleaner
pkgver=0.1.0
pkgrel=1
pkgdesc="Aero-styled TUI that removes desktop environments on Arch Linux and CachyOS"
arch=('x86_64' 'aarch64')
url="https://github.com/kuznix-code/aerode-cleaner"
license=('MIT')
depends=('glibc' 'libgcc' 'pacman' 'systemd' 'kbd' 'coreutils')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a9dd815a3af2d0a964a5bb344a12fa3079f05b10e7829047dac1128e20abde62')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
