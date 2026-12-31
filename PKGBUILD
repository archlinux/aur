# Maintainer: Mapiah developers <contact@mapiah.org>
#
# Made from packaging/linux/aur/PKGBUILD.in of
# https://github.com/rsevero/mapiah by make_aur_package.sh: change it there.
pkgname=mapiah-multiwindow-bin
pkgver=2.0.0
pkgrel=1
pkgdesc='User friendly graphical interface for cave mapping with Therion, with several windows (experimental)'
arch=('x86_64')
url='https://mapiah.org'
license=('GPL-3.0-or-later')
depends=('glibc' 'gtk3' 'libgcc' 'libglvnd' 'libstdc++')
optdepends=('therion: compile the maps')
provides=("mapiah-multiwindow=$pkgver")
conflicts=('mapiah-multiwindow')
# libapp.so is Dart code, not an ordinary library: stripping can break it.
options=('!strip' '!debug')
source=("https://github.com/rsevero/mapiah/releases/download/v$pkgver/Mapiah-multiwindow-$pkgver-linux-amd64.deb")
sha256sums=('7cb7d8adb539776f87b9c71ab15f519ba056398602531119d4c3ba30ce09f2d2')

package() {
  bsdtar -xf data.tar.xz -C "$pkgdir"

  # Mapiah reads which package it is from here: keep it in step with
  # mpLinuxPackageMarkerAur in lib/src/constants/mp_constants.dart.
  printf 'aur\n' > "$pkgdir/usr/lib/mapiah-multiwindow/data/package"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir/usr/share/doc/mapiah-multiwindow/copyright" "$pkgdir/usr/share/licenses/$pkgname/"
  rm -r "$pkgdir/usr/share/doc"
}
