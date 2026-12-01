# Maintainer: sen

pkgname=dualsensectl-gui
pkgver=0.1.0
pkgrel=1
pkgdesc="Desktop GUI for dualsensectl: lightbar, LEDs, audio and adaptive triggers on a PS5 DualSense"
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
sha256sums=('db7180ac82cdefc0c2ed9e6c8d6af614f9c1e638f981bc71219741d01c5f2cad')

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
}
