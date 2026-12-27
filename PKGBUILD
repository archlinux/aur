# Maintainer: Victor Molostov <molostovvs at users dot noreply dot github dot com>
pkgname=boardmarked-bin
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
optdepends=(
  'shaderc: use your own scenes'
  'xdg-desktop-portal: follow the dark or light theme of the desktop'
  'xdg-utils: open config.toml, your scenes and their sources from boardmarked-gui'
)
provides=("boardmarked=$pkgver")
conflicts=(boardmarked)
options=(!strip !debug)
source=("$url/releases/download/v$pkgver/boardmarked-$pkgver-$CARCH-linux.tar.gz")
sha256sums=('931fe00e38bc4a8e447ff4bd7de730e0232dfc658904c965c6de868592715797')

prepare() {
  cd boardmarked
  sed -i 's#/boardmarked/bin/#/usr/bin/#' lib/systemd/user/boardmarked.service share/applications/boardmarkedd.desktop
  mv share/licenses/boardmarked "share/licenses/$pkgname"
}

package() {
  install -d "$pkgdir/usr"
  cp -r --preserve=mode,timestamps boardmarked/{bin,lib,share} "$pkgdir/usr"
}
