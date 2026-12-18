# Maintainer: Sashetophizika

pkgname=hyprscratch
pkgver=0.7.1
pkgrel=1
pkgdesc="Improved scratchpad functionality for Hyprland"
keywords=('hyprland' 'scratchpad' 'wayland' 'window-manager' 'linux' 'rust')
url="https://github.com/sashetophizika/hyprscratch"
makedepends=('cargo')
depends=('hyprland')
optdepends=('fzf' 'rofi')
arch=('x86_64')
license=('MIT')
source=("https://github.com/sashetophizika/hyprscratch/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e77e71cd3de86a5d0bc3dc94d34aed51a0e2a5756a6abdd554f2a80e84e4c26d')

build() {
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cd "$pkgname-$pkgver"
  cargo build --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/$pkgname -t "$pkgdir/usr/bin"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
