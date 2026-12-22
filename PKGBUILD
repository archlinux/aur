# Maintainer: Marc Jose <marc@hahn-jose.de>
#
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: 0BSD
#
# The package of a release, as the release workflow built it on Arch Linux. tools/aur.py
# sets the version and the checksums after each release.

pkgname=kudari-bin
pkgver=0.10.0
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
sha256sums_x86_64=('a1c308ee873ebed6bfd25328de8692f799ec023bdb4e99469b611defbc62fe73')
sha512sums_x86_64=('f32203fba3191fb413aa8151eec403acdc7fc35d18e7cb4c758eee0b6b908069e30e385d5d2573c9735ec19b9a46d0caf8ba9aa3c2ccf9f1b31de547b3da1efc')

package() {
  cp -a usr "$pkgdir/"
  # Files of their own, as pacman can be set to leave out /usr/share/doc.
  install -Dm644 usr/share/doc/kudari/MIT.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 usr/share/doc/kudari/THIRD_PARTY_LICENSES -t "$pkgdir/usr/share/licenses/$pkgname"
}
