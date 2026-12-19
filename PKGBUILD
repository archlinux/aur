# Maintainer: Oguz Kagan Eren <oguzkaganeren@gmail.com>
pkgname=sennheiser-control-git
_pkgname=sennheiser-control
pkgver=0.1.0.r16.g2d3746a
pkgrel=1
pkgdesc="Local Bluetooth GAIA v3 controller for Sennheiser MOMENTUM 4/5, MTW 4/5, and ACCENTUM headsets built with Rust and gpui-kit"
arch=('x86_64' 'aarch64')
url="https://github.com/oguzkaganeren/Sennheiser-Control"
license=('MIT')
depends=(
  'fontconfig'
  'freetype2'
  'gcc-libs'
  'glibc'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'wayland'
)
makedepends=(
  'cargo'
  'git'
  'pkgconf'
)
optdepends=(
  'bluez-utils: fallback Bluetooth discovery via bluetoothctl if BlueZ D-Bus is unavailable'
  'libnotify: fallback desktop notifications via notify-send if session D-Bus is unavailable'
  'pipewire: live BlueZ codec readout and per-app ANC/EQ automation via pw-dump'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!lto')
source=("$_pkgname::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$_pkgname"
  local ver
  ver=$(grep -m1 '^version' Cargo.toml | sed -E 's/.*"([^"]+)".*/\1/')
  printf "%s.r%s.g%s" "$ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$srcdir/$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$srcdir/$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$srcdir/$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd "$srcdir/$_pkgname"
  install -Dm755 "target/release/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "assets/$_pkgname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
  install -Dm644 "assets/$_pkgname.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_pkgname.svg"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$_pkgname/README.md"
}
