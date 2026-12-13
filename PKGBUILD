# Maintainer: Nauris Steins <me@naurissteins.com>
pkgname=sweets-bin
_release=0.15.0-beta.6
pkgver=${_release//-/}
pkgrel=1
pkgdesc='Dynamic Wayland compositor with Lua configuration (prebuilt)'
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
sha256sums_x86_64=('06e9f0bd8be78a5b18844c4930042638649d9a9b5c343f2f2ea582c0d47f8efc')
sha256sums_aarch64=('581c9c1af042552484b7f0e2a082c74a3b3bdb1b3967d5c7c398c04ad586bf89')

package() {
  cp -a --no-preserve=ownership "$srcdir/usr" "$pkgdir/"
}
