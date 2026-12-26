# Maintainer: GoodbyeNJN <cc@fuckwall.cc>

pkgname=biri-dev-bin
pkgver=26.4.0.r20261226101505.g64218b5
pkgrel=1
pkgdesc='Scrollable-tiling Wayland compositor with Biri enhancements'
arch=('x86_64')
url='https://github.com/barrulus/biri'
license=('GPL-3.0-or-later')
depends=(
    'glibc'
    'cairo'
    'glib2'
    'libdisplay-info.so'
    'libgcc'
    'libinput'
    'libpipewire'
    'libxkbcommon'
    'libglvnd'
    'mesa'
    'pango'
    'pixman'
    'seatd'
    'wayland'
    'systemd'
    'dbus'
    'procps-ng'
)
optdepends=(
    'xwayland-satellite: X11 applications'
    'xdg-desktop-portal-gnome: screencasting'
    'xdg-desktop-portal-gtk: desktop portals'
    'gnome-keyring: secret portal'
    'fuzzel: application launcher' 'alacritty: terminal' 'mako: notifications'
)
provides=('niri')
conflicts=(
    'niri'
    'niri-git'
    'niri-bin'
    'biri-git'
)
options=('!debug' '!strip')
source=("${pkgname}-${pkgver}.pkg.tar.zst::https://github.com/barrulus/biri/releases/download/development/biri-arch-x86_64.pkg.tar.zst")
sha256sums=('49caffe8ffe40355d25ae7678d3eb08c3bbd8b2b8c9bdd7cfd82ec8f87b1fcfa')

package() {
    cp -a "$srcdir/usr/." "$pkgdir/usr/"
}
