# Maintainer: Marc Jose <marc@hahn-jose.de>
#
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: 0BSD
#
# The package of a release, as the release workflow built it on Arch Linux. tools/aur.py
# sets the version and the checksums after each release.

pkgname=kudari-bin
pkgver=0.7.0
pkgrel=1
pkgdesc='A drop-down terminal for KDE Plasma on Wayland'
arch=('x86_64')
url='https://github.com/MarcJose/kudari'
# The program contains a copy of alacritty_terminal, which is under Apache-2.0.
license=('MIT AND Apache-2.0')
depends=(
  'glibc' 'libgcc' 'libstdc++' 'hicolor-icon-theme'
  'qt6-base' 'qt6-declarative' 'qt6-svg' 'qt6-wayland' 'layer-shell-qt' 'qqc2-desktop-style'
  'kcolorscheme' 'kconfig' 'kconfigwidgets' 'kcoreaddons' 'kcrash' 'kdeclarative'
  'kglobalaccel' 'ki18n' 'kio' 'kirigami' 'kirigami-addons' 'knotifications' 'knotifyconfig'
  'kstatusnotifieritem' 'kwayland' 'kwidgetsaddons' 'kwindowsystem' 'kxmlgui'
)
provides=("kudari=$pkgver")
conflicts=('kudari')
# The program of the release comes stripped: there is no debug information to split off.
options=('!debug')
source_x86_64=("$url/releases/download/v$pkgver/kudari-$pkgver-$CARCH-linux.tar.xz")
sha256sums_x86_64=('93723cecc989c2c34d1de03b087c8290561fa4ec0cee0178f7b12a2458ec2a2a')
sha512sums_x86_64=('3ef46b8a67ae457aa46c54488f384da913bda4c806ea9df3f10cc0ac5b4409149701c5ce920253ce3daae14cbb6c88e5c753d0d9b29f5ea3267242188924b308')

package() {
  cp -a usr "$pkgdir/"
  # Files of their own, as pacman can be set to leave out /usr/share/doc.
  install -Dm644 usr/share/doc/kudari/MIT.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 usr/share/doc/kudari/THIRD_PARTY_LICENSES -t "$pkgdir/usr/share/licenses/$pkgname"
}
