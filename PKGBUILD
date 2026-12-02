# Maintainer: sen

pkgname=dualsensectl-gui
pkgver=0.3.0
pkgrel=1
pkgdesc="Desktop GUI for dualsensectl: lightbar, LEDs, audio, adaptive triggers and Xbox 360 emulation for a PS5 DualSense"
arch=('x86_64' 'aarch64')
url="https://gitlab.com/00sen/dualsensectl-gui"
license=('MIT')
depends=(
  'dualsensectl'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  # loaded at runtime by eframe/winit/glutin
  'libglvnd'
  'libxkbcommon'
  'wayland'
  'libx11'
  'libxcursor'
  'libxi'
  'libxrandr'
)
makedepends=('cargo' 'git')
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('7aed95b0d33c9bd2d492d89ed7c71a1302600a3b9c113da6d68b93d9e87193e9')

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$pkgname"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "assets/$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
  install -Dm644 "assets/$pkgname.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$pkgname.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  # hidraw (dualsensectl) and /dev/uinput (Xbox mode) access without Steam's
  # rules. pacman's udev-reload hook applies it on install, no reconnect needed.
  install -Dm644 "assets/70-$pkgname.rules" "$pkgdir/usr/lib/udev/rules.d/70-$pkgname.rules"
}
