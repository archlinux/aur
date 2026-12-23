# Maintainer: Marc Jose <marc@hahn-jose.de>
#
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: 0BSD
#
# The package of a release, as the release workflow built it on Arch Linux. tools/aur.py
# sets the version and the checksums after each release.

pkgname=minamo-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Retrieve, filter and sort Arch Linux mirrors for pacman'
arch=('x86_64')
url='https://github.com/MarcJose/minamo'
license=('MIT')
depends=('glibc' 'libgcc')
provides=("minamo=$pkgver")
conflicts=('minamo')
# The program of the release comes stripped: there is no debug information to split off.
options=('!debug')
backup=('etc/minamo/config')
source_x86_64=("$url/releases/download/v$pkgver/minamo-$pkgver-$CARCH-linux.tar.xz")
sha256sums_x86_64=('98d17972d7cacf37d9083b2c270588c7e8eeb72c9f996ebc12e13a24e12aac0b')
sha512sums_x86_64=('166277664cd8189f53b51cdfe2582fcb26417abe0cadc4ed47efd1ade385e0c7da2cb18fdc07ea4034c46312c0d84fd71eb0d316df935e3777c488a0fb2ffa80')

package() {
  cp -a usr "$pkgdir/"
  install -Dm644 usr/share/doc/minamo/minamo.conf "$pkgdir/etc/minamo/config"
  mv "$pkgdir/usr/share/licenses/minamo" "$pkgdir/usr/share/licenses/$pkgname"
  # Here as well, as pacman can be set to leave out /usr/share/doc.
  install -Dm644 usr/share/doc/minamo/THIRD_PARTY_LICENSES -t "$pkgdir/usr/share/licenses/$pkgname"
}
