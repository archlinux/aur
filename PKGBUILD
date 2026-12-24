# Maintainer: Marc Jose <marc@hahn-jose.de>
#
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: 0BSD
#
# The package of a release, as the release workflow built it on Arch Linux. tools/aur.py
# sets the version and the checksums after each release.

pkgname=kudari-gnome-bin
pkgver=0.11.0
pkgrel=1
pkgdesc='A drop-down terminal for the GNOME desktop'
arch=('x86_64')
url='https://github.com/MarcJose/kudari'
# The program contains a copy of alacritty_terminal, which is under Apache-2.0.
# THIRD_PARTY_LICENSES has all the others.
license=('MIT AND Apache-2.0')
# GNOME Shell runs the extension that places the window.
depends=('glibc' 'libgcc' 'glib2' 'gtk4' 'libadwaita' 'cairo' 'graphene' 'pango' 'gnome-shell' 'hicolor-icon-theme')
provides=("kudari-gnome=$pkgver")
conflicts=('kudari-gnome')
# The program of the release comes stripped: there is no debug information to split off.
options=('!debug')
source_x86_64=("$url/releases/download/v$pkgver/kudari-gnome-$pkgver-$CARCH-linux.tar.xz")
sha256sums_x86_64=('d25ab5bb7a6b7002e6efe3f9e53491790cdcc757ba08e423d98c11df0272d54d')
sha512sums_x86_64=('2078a4a4601318332043952512564be0bb75550f69d2867ab1f9f195a03cc912a1a3cc9f719d240aa2caa41c658b268eff50e7519ad45f0194fe2385cb0e6e08')

package() {
  cp -a usr "$pkgdir/"
  # Files of their own, as pacman can be set to leave out /usr/share/doc.
  install -Dm644 usr/share/doc/kudari-gnome/MIT.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 usr/share/doc/kudari-gnome/THIRD_PARTY_LICENSES -t "$pkgdir/usr/share/licenses/$pkgname"
}
