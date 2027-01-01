# Maintainer: Mapiah developers <contact@mapiah.org>
#
# Made from packaging/linux/aur/PKGBUILD.in of
# https://github.com/rsevero/mapiah by make_aur_package.sh: change it there.
pkgname=mapiah-multiwindow-bin
pkgver=2.1.0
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
sha256sums=('79c6119cadf23b2dd99f65d60b5471023af2b7be24588a74031530e8940e5dbe')

package() {
  bsdtar -xf data.tar.xz -C "$pkgdir"

  # Mapiah reads which package it is from here: keep it in step with
  # mpLinuxPackageMarkerAur in lib/src/constants/mp_constants.dart.
  printf 'aur\n' > "$pkgdir/usr/lib/mapiah-multiwindow/data/package"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir/usr/share/doc/mapiah-multiwindow/copyright" "$pkgdir/usr/share/licenses/$pkgname/"
  rm -r "$pkgdir/usr/share/doc"
}
