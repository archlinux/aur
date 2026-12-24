# Maintainer: Marc Jose <marc@hahn-jose.de>
#
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: 0BSD
#
# The package of a release, as the release workflow built it on Arch Linux. tools/aur.py
# sets the version and the checksums after each release.

pkgname=kudari-cosmic-bin
pkgver=0.11.0
pkgrel=1
pkgdesc='A drop-down terminal for the COSMIC desktop'
arch=('x86_64')
url='https://github.com/MarcJose/kudari'
# The program contains a copy of alacritty_terminal, which is under Apache-2.0, and the toolkit of
# COSMIC, which is under MPL-2.0. THIRD_PARTY_LICENSES has all the others.
license=('MIT AND Apache-2.0 AND MPL-2.0')
depends=('glibc' 'libgcc' 'libxkbcommon' 'wayland' 'libglvnd' 'hicolor-icon-theme')
optdepends=(
  'vulkan-driver: draw with the graphics card'
  'xdg-desktop-portal-cosmic: choose files'
  'xdg-desktop-portal-gtk: print'
)
provides=("kudari-cosmic=$pkgver")
conflicts=('kudari-cosmic')
# The program of the release comes stripped: there is no debug information to split off.
options=('!debug')
source_x86_64=("$url/releases/download/v$pkgver/kudari-cosmic-$pkgver-$CARCH-linux.tar.xz")
sha256sums_x86_64=('a5758422fad5444af02794159e69ed230735fa84aca1021a0f5dcf28ca4f7cec')
sha512sums_x86_64=('462947af3916335a6000df03c64b3a10eaa1c40d141d33e6d3e978aad61ecfd753db1151b516fff1e70e66a4b09bb8de9ac2075768022071389707c429d3da81')

package() {
  cp -a usr "$pkgdir/"
  # Files of their own, as pacman can be set to leave out /usr/share/doc.
  install -Dm644 usr/share/doc/kudari-cosmic/MIT.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 usr/share/doc/kudari-cosmic/THIRD_PARTY_LICENSES -t "$pkgdir/usr/share/licenses/$pkgname"
}
