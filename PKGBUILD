# Maintainer: keemcophoff
pkgname=ergohaven-entropy-bin
pkgver=0.8
pkgrel=1
pkgdesc="Configurator for Vial-QMK and Vial-RMK keyboards and input devices"
arch=('x86_64')
url="https://github.com/ergohaven/entropy"
license=('GPL-3.0-or-later')
depends=(
  'glibc>=2.39'
  'gcc-libs'
  'hicolor-icon-theme'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrender'
  'wayland'
)
optdepends=(
  'xdg-desktop-portal: file dialogs'
  'ibus: Text Expander on Wayland'
)
provides=("ergohaven-entropy=$pkgver")
conflicts=('ergohaven-entropy' 'entropy')
options=('!strip' '!debug')
install=ergohaven-entropy.install
source=("$url/releases/download/v$pkgver/entropy-v$pkgver-x86_64.pkg.tar.zst")
sha256sums=('1dad1f782c731586159073a648f3ea744b23a7416133c57ca4451b72f470bd08')

package() {
  install -Dm755 usr/bin/entropy -t "$pkgdir/usr/bin"
  install -Dm644 usr/share/applications/entropy.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 usr/share/metainfo/com.ergohaven.entropy.metainfo.xml -t "$pkgdir/usr/share/metainfo"
  cp -r --no-preserve=ownership usr/share/icons "$pkgdir/usr/share/"

  # /usr/lib/udev/rules.d/59-vial.rules is owned by vial-appimage; the app only recognises this filename
  install -Dm644 usr/lib/udev/rules.d/59-vial.rules -t "$pkgdir/etc/udev/rules.d"
}
