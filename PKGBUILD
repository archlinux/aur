# Maintainer: ruslan
# SPDX-License-Identifier: BSD-2-Clause

pkgname=kemoji-steamos-bin
pkgver=0.2.r126.g161aa2a
pkgrel=1
pkgdesc="KDE emoji data and QML components built for SteamOS 3.9.5"
arch=('x86_64')
url="https://invent.kde.org/libraries/kemoji"
license=('LGPL-2.0-or-later' 'LGPL-3.0-only' 'Unicode-3.0')
depends=(
    'ki18n>=6.28' 'ki18n<6.29'
    'kirigami>=6.28' 'kirigami<6.29'
    'qt6-base>=6.11.1' 'qt6-base<6.12'
    'qt6-declarative>=6.11.1' 'qt6-declarative<6.12'
)
provides=("kemoji=$pkgver")
conflicts=('kemoji' 'kemoji-git')
options=('!strip' '!debug')
_release=v0.1.0-steamos
_archive="kemoji-git-${pkgver}-1-x86_64.pkg.tar.zst"
source=("https://github.com/tguruslan/plasma-keyboard-full/releases/download/${_release}/${_archive}")
noextract=("$_archive")
sha256sums=('cdb5f977d4e5701c9c18dd11a1e6cad9719997e6626e8c2d3b1804a64956fe31')

package() {
    bsdtar -xf "$srcdir/$_archive" -C "$pkgdir" usr
}
