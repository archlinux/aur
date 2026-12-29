# Maintainer: keemcophoff
pkgname=ergohaven-entropy-bin
pkgver=0.9
pkgrel=1
pkgdesc="Configurator for Vial-QMK and Vial-RMK keyboards and input devices"
arch=('x86_64')
url="https://github.com/ergohaven/entropy"
license=('GPL-3.0-or-later')
depends=(
  'glibc>=2.39'
  'libgcc'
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
provides=("ergohaven-entropy=$pkgver" "entropy-eh=$pkgver")
conflicts=('ergohaven-entropy' 'entropy-eh')
options=('!strip' '!debug')
install=ergohaven-entropy.install
source=("$url/releases/download/v$pkgver/entropy-v$pkgver-x86_64.pkg.tar.zst")
sha256sums=('777400ee2ce1f4eff00975c7123784c07819b1486295f97847af5c4db749d24e')

package() {
  install -Dm755 usr/bin/entropy-eh -t "$pkgdir/usr/bin"
  install -Dm644 usr/share/applications/entropy-eh.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 usr/share/metainfo/com.ergohaven.entropy.metainfo.xml -t "$pkgdir/usr/share/metainfo"
  cp -r --no-preserve=ownership usr/share/icons "$pkgdir/usr/share/"

  # /usr/lib/udev/rules.d/59-vial.rules is owned by vial-appimage; the app only recognises this filename
  install -Dm644 usr/lib/udev/rules.d/59-vial.rules -t "$pkgdir/etc/udev/rules.d"
}
