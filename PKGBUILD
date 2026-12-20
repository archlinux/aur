# Maintainer: Justin Slay <justin.slay@gmail.com>
pkgname=fw-fanctrl-gui-git
pkgver=0.2.0.r2.g21ef5d8
pkgrel=1
pkgdesc="Graphical fan curve editor and tray controller for fw-fanctrl on Framework laptops (git)"
arch=('x86_64')
url="https://github.com/jslay88/fw-fanctrl-gui"
license=('MIT')
depends=(
  'fw-fanctrl'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
)
makedepends=('cargo' 'fontconfig' 'freetype2' 'git')
optdepends=(
  'gnome-shell-extension-appindicator: tray icon support on GNOME Shell'
  'vulkan-driver: Vulkan rendering instead of OpenGL'
  'xdg-desktop-portal: import and export file dialogs'
)
provides=('fw-fanctrl-gui')
conflicts=('fw-fanctrl-gui')
# makepkg's LTO flags turn the C code in wayland-backend into objects that the
# linker Rust uses cannot read.
options=('!lto' '!strip')
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd fw-fanctrl-gui
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd fw-fanctrl-gui
  cargo fetch --locked
}

build() {
  cd fw-fanctrl-gui
  CARGO_TARGET_DIR=target make build
}

package() {
  cd fw-fanctrl-gui
  CARGO_TARGET_DIR=target make install DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
