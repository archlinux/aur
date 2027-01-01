# Maintainer: Nauris Steins <me@naurissteins.com>
pkgname=sweets-bin
_release=0.17.0-beta.8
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
sha256sums_x86_64=('b920422aeadd7474301d4941c0fe09fca07485d337d45d3959b6775bd94f1963')
sha256sums_aarch64=('8d1b6269f224de0a0420cfff6d40985fb269e81c9e17fc707b92ca606ff9962a')

package() {
  cp -a --no-preserve=ownership "$srcdir/usr" "$pkgdir/"
}
