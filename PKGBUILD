# Maintainer: Marc Jose <marc@hahn-jose.de>
#
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: 0BSD
#
# The package of a release, as the release workflow built it on Arch Linux. tools/aur.py
# sets the version and the checksums after each release.

pkgname=kudari-bin
pkgver=0.7.1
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
sha256sums_x86_64=('76294c138063d61f1914ff8e27733f248d427de03e6f744aaef1f7c638729784')
sha512sums_x86_64=('52b7f8600b700334eec207cfb2033bf4ab60952929204b7f0822c2c53cf95ecbf333fc93a8ccb0cbff6ca20c6180b93c49a714341cbd4a9d21f7f2afdc565baa')

package() {
  cp -a usr "$pkgdir/"
  # Files of their own, as pacman can be set to leave out /usr/share/doc.
  install -Dm644 usr/share/doc/kudari/MIT.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 usr/share/doc/kudari/THIRD_PARTY_LICENSES -t "$pkgdir/usr/share/licenses/$pkgname"
}
