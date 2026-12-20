# Maintainer: Justin Slay <justin.slay@gmail.com>
pkgname=fw-fanctrl-gui-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Graphical fan curve editor and tray controller for fw-fanctrl on Framework laptops"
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
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'gnome-shell-extension-appindicator: tray icon support on GNOME Shell'
  'vulkan-driver: Vulkan rendering instead of OpenGL'
  'xdg-desktop-portal: import and export file dialogs'
)
provides=('fw-fanctrl-gui')
conflicts=('fw-fanctrl-gui')
options=('!strip')
source=(
  "${pkgname}-${pkgver}.deb::${url}/releases/download/v${pkgver}/fw-fanctrl-gui_${pkgver}_amd64.deb"
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/jslay88/fw-fanctrl-gui/v${pkgver}/LICENSE"
)
sha256sums=('0d5073772535d3870c060d586b419ddaa8500eac154ec617ca6a70c22e342707' 'f796518785096a46cae6ef35e1bbba60fa9879767561ec0e78607854f9720eb8')

package() {
  tar -xf data.tar.xz -C "$pkgdir"
  install -Dm644 "LICENSE-${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
