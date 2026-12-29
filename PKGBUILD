# Maintainer: Lucas Silva <lcdss@live.com>

pkgname=pc-remote-control-bin
_pkgname=pc-remote-control
pkgver=0.5.0
pkgrel=1
pkgdesc="Control this PC's media, sound, monitors and power from an Android phone or its own window"
arch=('x86_64')
url='https://github.com/lcdss/pc-remote-control'
license=('GPL-3.0-or-later')
depends=(
  'ddcutil'
  'glibc'
  'gtk4'
  'iproute2'
  'libgcc'
  'libpulse'
  'polkit'
  'systemd>=263'
)
optdepends=(
  'gnome-shell-extension-appindicator: show the tray icon on GNOME'
  'pipewire-pulse: control the sound with PipeWire'
  'pulseaudio: control the sound with PulseAudio'
)
provides=('pc-remote-control')
conflicts=('pc-remote-control')
options=('!strip' '!debug')
install=pc-remote-control.install
source=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb")
sha256sums=('8b84e3a70d9c4edc34aa725b495acafb25ad9e5c35d8384223a73b57ba4c2b2a')

package() {
  bsdtar -xf data.tar.xz -C "$pkgdir"

  install -dm755 "$pkgdir/usr/share/licenses"
  mv "$pkgdir/usr/share/doc/$_pkgname" "$pkgdir/usr/share/licenses/$pkgname"
  rmdir "$pkgdir/usr/share/doc"
}
