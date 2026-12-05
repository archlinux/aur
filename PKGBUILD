# Maintainer: Keon Cachia <keonfarrugia@gmail.com>
pkgname=canoe
pkgver=0.7.0
pkgrel=1
pkgdesc="Stacking Smithy-based Wayland compositor inspired by Windows 3.x"
arch=('x86_64')
url="https://github.com/roblillack/canoe"
license=('MIT')
depends=('freetype2' 'libgcc' 'libxkbcommon' 'glibc' 'fontconfig' 'mesa' 'seatd' 'libinput' 'pixman' 'systemd-libs')
optdepends=(
  'fuzzel: Default launcher'
  'foot: Default terminal emulator'
  'swaylock: Default screen locker'
)
makedepends=('cargo-nightly')
install=canoe.install
source=(
  canoe-$pkgver::https://github.com/roblillack/canoe/archive/refs/tags/v"$pkgver".tar.gz
)
sha256sums=('8e5eb3e474319bb92f916c3cdd9c7c02f1faf50c24c95c0096dae78cfa367332')

prepare() {
  cd "$srcdir/$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=nightly
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=nightly
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen --all-features
}
check() {
  cd "$srcdir/$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=nightly
  cargo test --frozen --all-features
}
package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"

  install -Dm0744 -t "$pkgdir/usr/share/licenses/$pkgname/" "LICENSE"
}

# vim:set ts=2 sw=2 et:
