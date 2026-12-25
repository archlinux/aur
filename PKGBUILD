# Maintainer: Nauris Steins <me@naurissteins.com>
pkgname=sweets-bin
_release=0.16.0-beta.7
pkgver=${_release//-/}
pkgrel=1
pkgdesc='Dynamic Wayland compositor with Lua configuration'
arch=('x86_64' 'aarch64')
url='https://github.com/sweetwm/Sweets'
license=('GPL-3.0-or-later')
depends=('cairo' 'glib2' 'glibc' 'libgcc' 'libglvnd' 'libinput>=1.23'
         'libxkbcommon' 'mesa' 'pango' 'seatd' 'systemd-libs' 'wayland')
optdepends=('foot: default terminal shortcut'
            'xorg-xwayland: run X11 applications'
            'xdg-desktop-portal-gtk: file chooser and other desktop portals'
            'xdg-desktop-portal-wlr: screenshot and screen sharing portals')
provides=("sweets=$pkgver")
conflicts=('sweets' 'sweets-git')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$_release/sweets-$_release-x86_64-linux.tar.xz")
source_aarch64=("$url/releases/download/v$_release/sweets-$_release-aarch64-linux.tar.xz")
sha256sums_x86_64=('864850cae954d5773064b53a46a9d97bfd537ee1cf07bb50a5f8f488cf487656')
sha256sums_aarch64=('f4b3d112740c6cf48e9968fdf7fe5b8e0d2305b6e9c10f6f3be7cc5583cbdc9b')

package() {
  cp -a --no-preserve=ownership "$srcdir/usr" "$pkgdir/"
}
