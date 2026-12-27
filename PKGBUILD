# Maintainer: Victor Molostov <molostovvs at users dot noreply dot github dot com>
pkgname=boardmarked
pkgver=1.0.0
pkgrel=1
pkgdesc='Animated live wallpapers for Wayland (Hyprland, KDE, niri, Sway), GPU shaders'
arch=(x86_64)
url='https://github.com/molostovvs/boardmarked'
license=(AGPL-3.0-or-later MIT HPND-sell-variant LGPL-2.1-or-later OFL-1.1)
depends=(
  glibc
  hicolor-icon-theme
  libgcc
  libxkbcommon
  vulkan-driver
  vulkan-icd-loader
  wayland
)
makedepends=(cargo meson shaderc vulkan-headers wayland-protocols)
optdepends=(
  'shaderc: use your own scenes'
  'xdg-desktop-portal: follow the dark or light theme of the desktop'
  'xdg-utils: open config.toml, your scenes and their sources from boardmarked-gui'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('d41ae695a7f2f78a5dfe6b898afb71eab9d93f41fff9ba2940f37905b263ec13')

prepare() {
  cd $pkgname-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  export RUSTUP_TOOLCHAIN=stable CARGO_NET_OFFLINE=true
  arch-meson $pkgname-$pkgver build
  meson compile -C build
}

check() {
  export RUSTUP_TOOLCHAIN=stable
  meson test -C build --print-errorlogs config hyprland ipc scenes watch
  cargo test --frozen --workspace --manifest-path $pkgname-$pkgver/Cargo.toml --target-dir build/target
}

package() {
  meson install -C build --destdir "$pkgdir"
}
