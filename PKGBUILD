# Maintainer: Marc Jose <marc@hahn-jose.de>
#
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: 0BSD
#
# The package of a release, as the release workflow built it on Arch Linux. tools/aur.py
# sets the version and the checksums after each release.

pkgname=kudari-cosmic-bin
pkgver=0.10.0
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
sha256sums_x86_64=('e477b848e01e7efb8bd7006ec191729dc2079ce8929d4bdffe821df61da43a77')
sha512sums_x86_64=('de2cf702e79d94048283bffebe5ef74e288a2eb8fc018e89147fff8968d9db59ad9bd6431ed4238208a2ee3a0dbcf0c3e4a84e2cd08af7f5070ca41c79373a03')

package() {
  cp -a usr "$pkgdir/"
  # Files of their own, as pacman can be set to leave out /usr/share/doc.
  install -Dm644 usr/share/doc/kudari-cosmic/MIT.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 usr/share/doc/kudari-cosmic/THIRD_PARTY_LICENSES -t "$pkgdir/usr/share/licenses/$pkgname"
}
