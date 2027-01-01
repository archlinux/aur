# Maintainer: federico.cerruti <cerruti.federico@gmail.com>

pkgname=conflux-teams-bin
_name=conflux
pkgver=0.4.0
pkgrel=1
pkgdesc='Unofficial Microsoft Teams client for GNOME (ready-made program)'
arch=('x86_64')
url='https://github.com/wolfanger/conflux'
# Conflux is MIT; the rest is in the libraries built into the program
license=('MIT AND Apache-2.0 AND BSD-3-Clause AND ISC AND MPL-2.0 AND LGPL-2.1-or-later')
depends=(
  'alsa-lib'
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'graphene'
  'gst-libav'
  'gst-plugins-base'
  'gst-plugins-good'
  'gstreamer'
  'gtk4'
  'hicolor-icon-theme'
  'libadwaita'
  'libgcc'
  'libstdc++'
  'pango'
)
optdepends=(
  'chromium: sign in (or another Chromium-based browser)'
  'firefox: sign in'
  'gnome-shell-extension-appindicator: tray icon in GNOME'
  'libpipewire: cameras and screen sharing on Wayland'
  'libva: hardware video in calls (Intel, AMD; for NVIDIA use conflux-teams)'
  'xdg-desktop-portal: screen sharing on Wayland'
)
provides=("conflux-teams=$pkgver")
# Other programs that install /usr/bin/conflux: a file synchronizer and a blockchain node
conflicts=('conflux-teams' 'conflux' 'conflux-rust')
# The program is already stripped, so there is nothing for a debug package either
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/$_name-$pkgver-linux-x86_64.tar.zst")
sha256sums=('1f3aaeb35e57ae414ed5f3278725baf40f818fde4628e7d6b682343cede59976')

package() {
  cd "$_name-$pkgver-linux-x86_64"
  install -d "$pkgdir/usr"
  cp -r bin share "$pkgdir/usr/"
  mv "$pkgdir/usr/share/licenses/conflux-teams" "$pkgdir/usr/share/licenses/$pkgname"
}
