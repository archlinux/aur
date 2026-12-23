# SPDX-FileCopyrightText: 2026 SnapeTech contributors
# SPDX-License-Identifier: CC0-1.0
# Maintainer: keefshape
pkgname=kwing-bin
pkgver=0.3.80
pkgrel=1
pkgdesc='Kwi terminal fork with horizontal sidebar tabs and the Chocula theme'
arch=('x86_64')
url='https://github.com/snapetech-org/kwiNG'
license=('GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL')
depends=('kconfig' 'kcoreaddons' 'kcolorscheme' 'kdbusaddons' 'kguiaddons' 'ki18n'
         'kio' 'kirigami' 'kirigami-addons' 'kirigami-app-components'
         'kitemmodels' 'knotifications' 'kpty' 'kwindowsystem' 'libghostty-vt>=1.1.0'
         'libx11' 'ncurses' 'qqc2-desktop-style' 'qt6-base' 'qt6-declarative')
provides=("kwing=$pkgver")
conflicts=('kwing' 'kwing-git' 'kwi' 'kwi-git')
options=('!debug' '!strip')
source=("kwing-$pkgver-arch-x86_64.tar.gz::$url/releases/download/v$pkgver/kwing-arch-x86_64.tar.gz")
sha256sums=('2a449aa226d0ab21e8003784c575fd0a2d3d14c90b69d80801058b6d6e79ace3')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
