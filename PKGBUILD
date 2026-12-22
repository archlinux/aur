# Maintainer: Marc Jose <marc@hahn-jose.de>
#
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: 0BSD
#
# The package of a release, as the release workflow built it on Arch Linux. tools/aur.py
# sets the version and the checksums after each release.

pkgname=kudari-gnome-bin
pkgver=0.10.0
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
sha256sums_x86_64=('5b0b0b9dcb20e714eeba7566c84ccd7da7004ca052bd9a3c4363bd489644f5ad')
sha512sums_x86_64=('c0ae4ebe7f1325d2cb673434a2a8a04675a80b5fc9e74c71175ac04c7976b15fd4d24d063bf4f069d7a84130eb011834a3c78a01bb67a96d3edfd794b250f2a8')

package() {
  cp -a usr "$pkgdir/"
  # Files of their own, as pacman can be set to leave out /usr/share/doc.
  install -Dm644 usr/share/doc/kudari-gnome/MIT.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 usr/share/doc/kudari-gnome/THIRD_PARTY_LICENSES -t "$pkgdir/usr/share/licenses/$pkgname"
}
