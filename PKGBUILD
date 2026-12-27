# Maintainer: Jonatan Jonasson <notes@madeingotland.com> https://aur.archlinux.org/account/Notes

pkgname=wayland-use
pkgver=0.1.1
pkgrel=1
pkgdesc='Lets AI agents use background windows on Hyprland with JavaScript, over MCP or the command line'
arch=('x86_64')
url='https://github.com/OneNoted/wayland-use'
license=('MIT')
depends=(
  'at-spi2-core'
  'cairo'
  'glibc'
  'hyprland>=0.57.1'
  'libevdev'
  'libgcc'
  'libstdc++'
  'libxkbcommon'
  'wayland'
)
makedepends=('cargo')
optdepends=('ffmpeg: record what agents do')
options=('!debug' '!lto')
source=("$url/releases/download/v$pkgver/wayland-use-$pkgver-source.tar.gz")
sha256sums=('e44559b8b872f5f82a756f5a102a7f06ff8639037a7e0ab47fa00aedc9ed8e9a')

prepare() {
  cd "wayland-use-$pkgver"

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "wayland-use-$pkgver"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CFLAGS+=" -ffile-prefix-map=$srcdir=."
  cargo build --frozen --release --features viewer -p wayland-use -p wayland-use-hyprland
  tools/plugin target/release/libwayland_use_hyprland.a build/wayland-use-hyprland.so
}

check() {
  cd "wayland-use-$pkgver"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release --features viewer
}

package() {
  cd "wayland-use-$pkgver"

  install -Dm755 target/release/wayland-use "$pkgdir/usr/bin/wayland-use"
  install -Dm755 -t "$pkgdir/usr/lib/wayland-use" target/release/wayland-use-watch build/wayland-use-hyprland.so
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE NOTICES
}
